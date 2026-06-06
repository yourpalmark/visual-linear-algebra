"""
Visual style — a palette drawn from forest floors, tide pools, and evening skies.
Dark backgrounds let color breathe, the way stars need night to shine.
"""

import matplotlib.pyplot as plt
import matplotlib as mpl

BACKGROUND = "#12161a"
GRID = "#1e2830"
AXIS = "#2e3d4a"

PALETTE = [
    "#f0b844",  # golden — the sun through leaves
    "#5fc4a0",  # seafoam — a tidal shore
    "#e07b5a",  # terracotta — sun-baked earth
    "#8bb4e8",  # sky blue — open horizon
    "#c78cd4",  # violet — twilight
    "#e8c87a",  # warm sand
]

TEXT = "#c8d8e0"
TEXT_DIM = "#5a7080"


def make_axes(figsize=(8, 8), xlim=(-5, 5), ylim=(-5, 5)):
    """Create a styled figure and axes — the canvas before any math appears."""
    fig, ax = plt.subplots(figsize=figsize, facecolor=BACKGROUND)
    ax.set_facecolor(BACKGROUND)

    ax.set_xlim(xlim)
    ax.set_ylim(ylim)

    # Grid
    ax.grid(True, color=GRID, linewidth=0.8, linestyle="-", zorder=0)
    ax.set_axisbelow(True)

    # Axis lines through origin
    ax.axhline(0, color=AXIS, linewidth=1.2, zorder=1)
    ax.axvline(0, color=AXIS, linewidth=1.2, zorder=1)

    # Ticks and spine styling
    ax.tick_params(colors=TEXT_DIM, labelsize=9)
    for spine in ax.spines.values():
        spine.set_visible(False)

    ax.set_aspect("equal")

    return fig, ax


def style_text(ax, x, y, text, color=None, fontsize=11, ha="left", va="bottom"):
    ax.text(
        x, y, text,
        color=color or TEXT,
        fontsize=fontsize,
        ha=ha, va=va,
        fontfamily="monospace",
    )
