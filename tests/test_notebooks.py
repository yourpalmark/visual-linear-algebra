"""Guard the rules in CLAUDE.md that a student would otherwise notice by accident.

Lessons are MyST markdown files (the source of truth). jupytext reads each one as
a notebook, so these tests see exactly the cells a student will run. Fast checks
read the cells; the slow `notebooks` test runs every lesson end to end in a real
kernel, so a lesson that raises is caught before a student sees it.
"""

import base64
import io
import json
import re
import subprocess
import sys
from pathlib import Path

import jupytext
import matplotlib.image as mpimg
import matplotlib.pyplot as plt
import nbformat
import numpy as np
import pytest

NOTEBOOKS_DIR = Path(__file__).parent.parent / "notebooks"
LESSON_TIMEOUT_SECONDS = 300
# A figure counts as blank when under 1 % of its pixels differ from its background.
# The sparsest real figure measures about 2 %; a figure that failed to draw is 0 %.
MIN_FIGURE_INK = 0.01
BACKGROUND_TOLERANCE = 0.15  # summed RGB distance below which a pixel is "background"
OPEN_P = re.compile(r"<p[\s>]")  # <p> or <p style=...>, but not <pre>

# The numbered lessons and the welcome page. The studio references are tools for
# the author (still linted below), and notebooks/archive is kept only for reference.
LESSONS = sorted(NOTEBOOKS_DIR.glob("[0-9][0-9]_*.md"))
STUDIO = sorted((NOTEBOOKS_DIR / "studio").glob("*.md"))
# Everything a person writes in MyST: what must lint clean and run end to end.
AUTHORED = [*LESSONS, *STUDIO]

# The welcome page keeps its two "try it" cells visible on purpose: running a
# visible cell is how a first-time reader learns what a cell is.
VISIBLE_CODE_CELLS_ALLOWED = {"00_welcome.md"}


def figure_ink(png_base64: str) -> float:
    """The fraction of a saved figure's pixels that differ from its background.

    A figure that raised halfway, or drew onto the wrong axes, comes out as an
    empty canvas: one flat colour, so close to 0. Comparing against the median
    pixel (the background, since most of a figure is background) needs no
    knowledge of the colour scheme.
    """
    pixels = mpimg.imread(io.BytesIO(base64.b64decode(png_base64)), format="png")
    rgb = pixels[..., :3].reshape(-1, 3)  # drop alpha if present, one row per pixel
    background = np.median(rgb, axis=0)
    return float((np.abs(rgb - background).sum(axis=1) > BACKGROUND_TOLERANCE).mean())


def saved_figures(notebook: nbformat.NotebookNode) -> list[tuple[int, str]]:
    """(cell index, base64 PNG) for every figure an executed notebook stored."""
    return [
        (index, output["data"]["image/png"])
        for index, cell in enumerate(notebook.cells)
        if cell.cell_type == "code"
        for output in cell.outputs
        if "image/png" in output.get("data", {})
    ]


def read(path: Path) -> nbformat.NotebookNode:
    return jupytext.read(path)


@pytest.fixture(params=LESSONS, ids=lambda path: path.name)
def lesson_path(request: pytest.FixtureRequest) -> Path:
    path: Path = request.param
    return path


def test_lessons_were_found() -> None:
    assert LESSONS, f"no lesson files found under {NOTEBOOKS_DIR}"


def test_lesson_is_a_myst_notebook(lesson_path: Path) -> None:
    """Front matter must name the myst format, or jupytext reads it as plain markdown."""
    metadata = read(lesson_path).metadata
    assert metadata["jupytext"]["text_representation"]["format_name"] == "myst"
    assert metadata["kernelspec"]["name"] == "python3"


def test_lesson_is_valid_nbformat(lesson_path: Path) -> None:
    nbformat.validate(nbformat.v4.upgrade(read(lesson_path)))


def test_every_code_cell_hides_its_source(lesson_path: Path) -> None:
    if lesson_path.name in VISIBLE_CODE_CELLS_ALLOWED:
        pytest.skip("welcome page shows its demo cells on purpose")
    visible = [
        index
        for index, cell in enumerate(read(lesson_path).cells)
        if cell.cell_type == "code"
        and not cell.metadata.get("jupyter", {}).get("source_hidden")
    ]
    assert not visible, f"code cells {visible} must set jupyter.source_hidden"


def test_no_sys_path_manipulation(lesson_path: Path) -> None:
    """linalg is an installed package; a lesson that edits sys.path is masking a bad environment."""
    offenders = [
        number
        for number, line in enumerate(lesson_path.read_text().splitlines(), start=1)
        if "sys.path" in line
    ]
    assert not offenders, f"sys.path used on lines {offenders}; run `uv sync` instead"


def test_details_paragraphs_stay_on_one_line(lesson_path: Path) -> None:
    """A <p> split across lines makes Jupyter's renderer open the <details> block."""
    broken: list[int] = []
    for index, cell in enumerate(read(lesson_path).cells):
        if cell.cell_type != "markdown" or "<details" not in cell.source:
            continue
        if any(
            len(OPEN_P.findall(line)) > line.count("</p>")
            for line in cell.source.splitlines()
        ):
            broken.append(index)
    assert not broken, f"multi-line <p> inside <details> in cells {broken}"


@pytest.mark.parametrize("path", AUTHORED, ids=lambda path: path.name)
def test_lesson_code_is_lint_clean(path: Path) -> None:
    """Run ruff over a lesson's code cells, using the project's own rules.

    Ruff cannot read MyST markdown, and it skips the generated .ipynb files because
    git ignores them. So hand it the notebook on stdin, named as the .ipynb it would
    be: ruff then applies the same settings (including the notebook-style ignores in
    pyproject.toml) that it would to a file on disk. Nothing is written anywhere.
    """
    notebook = jupytext.writes(read(path), fmt="ipynb")
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "ruff",
            "check",
            "--stdin-filename",
            str(path.with_suffix(".ipynb")),
            "--output-format",
            "json",
            "-",
        ],
        input=notebook,
        capture_output=True,
        text=True,
        cwd=NOTEBOOKS_DIR.parent,  # so ruff finds pyproject.toml
        check=False,
    )
    assert result.returncode in (0, 1), f"ruff failed to run:\n{result.stderr}"
    cells = read(path).cells
    findings = [
        f"cell {f['cell']}, line {f['location']['row']}: {f['code']} {f['message']}\n"
        f"    {cells[f['cell'] - 1].source.splitlines()[f['location']['row'] - 1].strip()}"
        for f in json.loads(result.stdout)
    ]
    assert not findings, f"{path.name}:\n" + "\n".join(findings)


@pytest.mark.notebooks
@pytest.mark.parametrize("path", AUTHORED, ids=lambda path: path.name)
def test_lesson_runs_top_to_bottom(path: Path, tmp_path: Path) -> None:
    """Run each lesson and studio reference the way a student would: jupytext executes it in a fresh process.

    A separate process keeps the kernel's event loop and any warnings it raises out
    of pytest (on Windows, Jupyter's messaging library warns about asyncio's default
    loop, and this project's pytest settings turn warnings into errors). The timeout
    turns a hung kernel into a failure instead of a stuck test run.
    """
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "jupytext",
            "--to",
            "ipynb",
            "--execute",
            # JupyterLab starts a lesson's kernel in the lesson's own folder; do the same.
            "--run-path",
            str(path.parent),
            "--output",
            str(tmp_path / f"{path.stem}.ipynb"),
            str(path),
        ],
        capture_output=True,
        text=True,
        timeout=LESSON_TIMEOUT_SECONDS,
        check=False,
    )
    assert result.returncode == 0, f"{path.name} failed:\n{result.stderr[-2000:]}"

    executed = nbformat.read(tmp_path / f"{path.stem}.ipynb", as_version=4)
    blank = [
        index
        for index, png in saved_figures(executed)
        if figure_ink(png) < MIN_FIGURE_INK
    ]
    assert not blank, f"{path.name}: figures in cells {blank} came out blank"


def png_of(*, draw: bool) -> str:
    """A small figure as base64 PNG, with or without anything drawn on it."""
    fig, ax = plt.subplots(figsize=(2, 2))
    if draw:
        ax.plot([0, 1], [0, 1], linewidth=4)
    else:
        ax.axis("off")
    buffer = io.BytesIO()
    fig.savefig(buffer, format="png")
    plt.close(fig)
    return base64.b64encode(buffer.getvalue()).decode()


def test_a_blank_figure_is_detected() -> None:
    assert figure_ink(png_of(draw=False)) < MIN_FIGURE_INK


def test_a_drawn_figure_is_not_blank() -> None:
    assert figure_ink(png_of(draw=True)) > MIN_FIGURE_INK
