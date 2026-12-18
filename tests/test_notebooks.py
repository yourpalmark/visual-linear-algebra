"""Guard the rules in CLAUDE.md that a student would otherwise notice by accident.

Fast checks read the notebook JSON. The slow `notebooks` test runs every lesson
end to end in a real kernel, so a lesson that raises is caught before a student sees it.
"""

import re
from pathlib import Path

import nbformat
import pytest
from nbclient import NotebookClient

NOTEBOOKS_DIR = Path(__file__).parent.parent / "notebooks"
EM_DASH = "\N{EM DASH}"
OPEN_P = re.compile(r"<p[\s>]")  # <p> or <p style=...>, but not <pre>

# Lessons and the welcome page. The studio references and the archive are not lessons.
LESSONS = sorted(NOTEBOOKS_DIR.glob("[0-9][0-9]_*.ipynb"))

# The welcome page keeps its two "try it" cells visible on purpose: running a
# visible cell is how a first-time reader learns what a cell is.
VISIBLE_CODE_CELLS_ALLOWED = {"00_welcome.ipynb"}


def read(path: Path) -> nbformat.NotebookNode:
    return nbformat.read(path, as_version=4)


@pytest.fixture(params=LESSONS, ids=lambda path: path.name)
def notebook_path(request: pytest.FixtureRequest) -> Path:
    path: Path = request.param
    return path


def test_lessons_were_found() -> None:
    assert LESSONS, f"no lesson notebooks found under {NOTEBOOKS_DIR}"


def test_notebook_is_valid_nbformat(notebook_path: Path) -> None:
    nbformat.validate(read(notebook_path))


def test_every_code_cell_hides_its_source(notebook_path: Path) -> None:
    if notebook_path.name in VISIBLE_CODE_CELLS_ALLOWED:
        pytest.skip("welcome page shows its demo cells on purpose")
    visible = [
        index
        for index, cell in enumerate(read(notebook_path).cells)
        if cell.cell_type == "code"
        and not cell.metadata.get("jupyter", {}).get("source_hidden")
    ]
    assert not visible, f"code cells {visible} must set jupyter.source_hidden"


def test_no_em_dashes(notebook_path: Path) -> None:
    offenders = [
        index
        for index, cell in enumerate(read(notebook_path).cells)
        if EM_DASH in cell.source
    ]
    assert not offenders, f"em dash in cells {offenders}; use ' - ' or reword"


def test_details_paragraphs_stay_on_one_line(notebook_path: Path) -> None:
    """A <p> split across lines makes Jupyter's renderer open the <details> block."""
    broken: list[int] = []
    for index, cell in enumerate(read(notebook_path).cells):
        if cell.cell_type != "markdown" or "<details" not in cell.source:
            continue
        if any(
            len(OPEN_P.findall(line)) > line.count("</p>")
            for line in cell.source.splitlines()
        ):
            broken.append(index)
    assert not broken, f"multi-line <p> inside <details> in cells {broken}"


@pytest.mark.notebooks
def test_notebook_runs_top_to_bottom(notebook_path: Path) -> None:
    notebook = read(notebook_path)
    NotebookClient(
        notebook,
        timeout=120,
        kernel_name="python3",
        resources={"metadata": {"path": str(notebook_path.parent)}},
    ).execute()
