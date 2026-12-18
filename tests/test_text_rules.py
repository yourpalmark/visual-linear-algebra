"""House rules about the words in this repository, enforced across every file.

These are not about any one lesson: a stray character in a script comment or a
README breaks the style just as much as one in a lesson, so the check walks the
whole tree rather than a list of lessons that can fall out of date.
"""

import subprocess
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).parent.parent
EM_DASH = "\N{EM DASH}"  # written as a name so this file does not contain the character

# Hand-written text. Generated files (.ipynb with outputs, uv.lock) are not ours to police.
TEXT_SUFFIXES = {".md", ".py", ".toml", ".yml", ".yaml"}
# notebooks/archive holds legacy lessons kept for reference and never edited.
ARCHIVE = REPO_ROOT / "notebooks" / "archive"


def hand_written_files() -> list[Path]:
    """Files git tracks, plus new ones it has not ignored.

    Asking git, instead of walking the folder, keeps virtual environments, tool
    caches and Jupyter's autosave checkpoints out without a list that can go stale.
    """
    listing = subprocess.run(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z"],
        capture_output=True,
        text=True,
        cwd=REPO_ROOT,
        check=True,
    ).stdout
    paths = (REPO_ROOT / name for name in listing.split("\0") if name)
    return sorted(
        path
        for path in paths
        if path.suffix in TEXT_SUFFIXES
        and path.is_file()
        and ARCHIVE not in path.parents
    )


FILES = hand_written_files()


def test_text_files_were_found() -> None:
    assert FILES, f"no text files found under {REPO_ROOT}"


@pytest.mark.parametrize(
    "path", FILES, ids=lambda path: str(path.relative_to(REPO_ROOT))
)
def test_no_em_dashes(path: Path) -> None:
    """Near a formula an em dash reads as a minus sign. Use a colon, a semicolon, or reword."""
    offenders = [
        number
        for number, line in enumerate(path.read_text().splitlines(), start=1)
        if EM_DASH in line
    ]
    assert not offenders, f"em dash on lines {offenders}"
