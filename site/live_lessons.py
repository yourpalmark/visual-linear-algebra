"""Prepare the lessons for the browser: one runnable notebook per lesson.

A live lesson runs in Pyodide (Python compiled to WebAssembly), which starts empty, so each
notebook gets two extra cells at the top (a note saying how to run it, and an install of what
the lesson imports) and asks for the Pyodide kernel by name. The lessons in
`notebooks/` are not changed; this writes copies.
"""

import sys
from pathlib import Path

import jupytext
import nbformat
from nbformat import NotebookNode

LESSONS = sorted(Path(__file__).parent.parent.glob("notebooks/[0-9][0-9]_*.md"))

# The lesson opens unrun, so without this a student sees no figures and no reason why. The menu is
# named, not the toolbar's double arrow: that one restarts the kernel and asks to confirm first.
RUN_NOTE = """\
**▶ To see the figures and move the sliders, choose Run → Run All Cells.**
The first run takes a little while: Python is loading inside your browser."""

# piplite is JupyterLite's installer. It finds `visual-linear-algebra` in the site's own `pypi/`
# folder, and takes numpy and matplotlib from Pyodide, which ships both.
SETUP_SOURCE = """\
import piplite

await piplite.install(["ipympl", "ipywidgets", "visual-linear-algebra"])"""


# The lessons ask for `python3`, which a browser does not have. Naming the kernel JupyterLite does
# have spares the student a "Select Kernel" dialog.
BROWSER_KERNEL = {
    "name": "python",
    "display_name": "Python (Pyodide)",
    "language": "python",
}


def with_setup_cell(notebook: NotebookNode) -> NotebookNode:
    """Return the notebook with the run note and the install cell ahead of everything else."""
    setup = nbformat.v4.new_code_cell(
        SETUP_SOURCE,
        metadata={"jupyter": {"source_hidden": True}, "tags": ["live-setup"]},
    )
    note = nbformat.v4.new_markdown_cell(RUN_NOTE, metadata={"tags": ["live-note"]})
    notebook.cells[0:0] = [note, setup]
    return notebook


def write_live_lessons(destination: Path) -> list[Path]:
    """Write `NN_name.ipynb` for every lesson into `destination`; return the paths."""
    destination.mkdir(parents=True, exist_ok=True)
    written = []
    for lesson in LESSONS:
        notebook = with_setup_cell(jupytext.read(lesson))
        notebook.metadata["kernelspec"] = BROWSER_KERNEL
        path = destination / lesson.with_suffix(".ipynb").name
        nbformat.write(notebook, path)
        written.append(path)
    return written


if __name__ == "__main__":
    for written_path in write_live_lessons(Path(sys.argv[1])):
        print(written_path)
