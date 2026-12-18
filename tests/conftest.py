"""Shared fixtures: draw figures headless so tests can inspect them."""

from collections.abc import Iterator

import matplotlib as mpl

mpl.use("Agg")  # a backend that renders to memory; no window needed

import matplotlib.pyplot as plt
import pytest


@pytest.fixture(autouse=True)
def headless_figures(monkeypatch: pytest.MonkeyPatch) -> Iterator[None]:
    """Make plt.show() a no-op and close every figure a test opened.

    Under Agg, plt.show() warns that the backend is non-interactive, and this
    project turns warnings into errors. The figure stays alive after the stubbed
    show(), so tests read it back with plt.gcf().
    """

    def show_nothing(*, block: bool | None = None) -> None:
        """Stand in for plt.show(); the figure stays open for inspection."""

    monkeypatch.setattr(plt, "show", show_nothing)
    yield
    plt.close("all")
