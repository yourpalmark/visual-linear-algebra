"""The library must stay installable in a browser (Pyodide), so its needs stay small."""

import tomllib
from pathlib import Path

PYPROJECT = Path(__file__).parent.parent / "pyproject.toml"

# What `import linalg` actually uses. Anything else belongs in the `lessons` or `dev` group,
# because a browser kernel cannot install JupyterLab, jupytext or ipykernel.
LIBRARY_NEEDS = {"numpy", "matplotlib"}


def distribution_name(requirement: str) -> str:
    """Return the bare package name from a requirement such as 'numpy>=2.4.6'."""
    for separator in "<>=!~;[ ":
        requirement = requirement.split(separator)[0]
    return requirement.lower()


def test_library_depends_only_on_numpy_and_matplotlib() -> None:
    project = tomllib.loads(PYPROJECT.read_text())["project"]
    assert {distribution_name(r) for r in project["dependencies"]} == LIBRARY_NEEDS


def test_students_still_get_the_lesson_tooling_from_uv_sync() -> None:
    config = tomllib.loads(PYPROJECT.read_text())
    assert "lessons" in config["tool"]["uv"]["default-groups"]
    lessons = {distribution_name(r) for r in config["dependency-groups"]["lessons"]}
    assert {"jupyterlab", "jupytext", "ipykernel", "ipympl", "ipywidgets"} <= lessons
