"""The browser copies of the lessons: the lessons themselves must stay untouched."""

import importlib.util
from pathlib import Path

import jupytext
import nbformat

ROOT = Path(__file__).parent.parent
SPEC = importlib.util.spec_from_file_location(
    "live_lessons", ROOT / "site" / "live_lessons.py"
)
assert SPEC is not None
assert SPEC.loader is not None
live_lessons = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(live_lessons)


def test_every_lesson_gets_a_live_copy_that_starts_with_note_and_install(
    tmp_path: Path,
) -> None:
    written = live_lessons.write_live_lessons(tmp_path)
    assert [p.stem for p in written] == [p.stem for p in live_lessons.LESSONS]
    for path in written:
        note, first = nbformat.read(path, as_version=4).cells[:2]
        assert note.cell_type == "markdown"
        assert "Run All Cells" in note.source
        assert first.cell_type == "code"
        assert "piplite.install" in first.source
        assert "visual-linear-algebra" in first.source


def test_live_copy_adds_exactly_two_cells_and_leaves_the_lesson_alone(
    tmp_path: Path,
) -> None:
    lesson = live_lessons.LESSONS[0]
    before = lesson.read_text()
    (live,) = [
        p for p in live_lessons.write_live_lessons(tmp_path) if p.stem == lesson.stem
    ]
    assert (
        len(nbformat.read(live, as_version=4).cells)
        == len(jupytext.read(lesson).cells) + 2
    )
    assert lesson.read_text() == before


def test_install_cell_asks_for_what_the_lessons_import() -> None:
    # ipympl draws the in-figure sliders; visual-linear-algebra is the `linalg` package.
    for package in ("ipympl", "ipywidgets", "visual-linear-algebra"):
        assert package in live_lessons.SETUP_SOURCE


def test_live_copy_asks_for_the_browser_kernel(tmp_path: Path) -> None:
    for path in live_lessons.write_live_lessons(tmp_path):
        assert (
            nbformat.read(path, as_version=4).metadata["kernelspec"]["name"] == "python"
        )
