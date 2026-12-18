"""Guard the rules in CLAUDE.md that a student would otherwise notice by accident.

Lessons are MyST markdown files (the source of truth). jupytext reads each one as
a notebook, so these tests see exactly the cells a student will run. Fast checks
read the cells; the slow `notebooks` test runs every lesson end to end in a real
kernel, so a lesson that raises is caught before a student sees it.
"""

import json
import re
import subprocess
import sys
from pathlib import Path

import jupytext
import nbformat
import pytest

NOTEBOOKS_DIR = Path(__file__).parent.parent / "notebooks"
EM_DASH = "\N{EM DASH}"
LESSON_TIMEOUT_SECONDS = 300
OPEN_P = re.compile(r"<p[\s>]")  # <p> or <p style=...>, but not <pre>

# The numbered lessons and the welcome page. The studio references are tools for
# the author (still linted below), and notebooks/archive is kept only for reference.
LESSONS = sorted(NOTEBOOKS_DIR.glob("[0-9][0-9]_*.md"))
STUDIO = sorted((NOTEBOOKS_DIR / "studio").glob("*.md"))

# The welcome page keeps its two "try it" cells visible on purpose: running a
# visible cell is how a first-time reader learns what a cell is.
VISIBLE_CODE_CELLS_ALLOWED = {"00_welcome.md"}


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


def test_no_em_dashes(lesson_path: Path) -> None:
    offenders = [
        number
        for number, line in enumerate(lesson_path.read_text().splitlines(), start=1)
        if EM_DASH in line
    ]
    assert not offenders, f"em dash on lines {offenders}; use ' - ' or reword"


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


@pytest.mark.parametrize("path", [*LESSONS, *STUDIO], ids=lambda path: path.name)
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
def test_lesson_runs_top_to_bottom(lesson_path: Path, tmp_path: Path) -> None:
    """Run the lesson the way a student would: jupytext executes it in a fresh process.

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
            str(lesson_path.parent),
            "--output",
            str(tmp_path / f"{lesson_path.stem}.ipynb"),
            str(lesson_path),
        ],
        capture_output=True,
        text=True,
        timeout=LESSON_TIMEOUT_SECONDS,
        check=False,
    )
    assert result.returncode == 0, (
        f"{lesson_path.name} failed:\n{result.stderr[-2000:]}"
    )
