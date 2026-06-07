"""
Visual style — a palette drawn from forest floors, tide pools, and evening skies.
Dark backgrounds let color breathe, the way stars need night to shine.
"""

import math

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.axes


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


def _nice_step(limit: float) -> int:
    """
    Pick a grid step based on the padded view limit.

    Step stays at 1 for any limit up to ~14, which covers vectors up to
    magnitude 10 (the interactive notebook range) after 40% padding is added.
    Beyond that, steps grow gradually through natural intervals.
    """
    if limit <= 14:   return 1   # extent  ≤ 10
    if limit <= 28:   return 2   # extent  ≤ 20
    if limit <= 70:   return 5   # extent  ≤ 50
    if limit <= 140:  return 10  # extent  ≤ 100
    if limit <= 350:  return 50  # extent  ≤ 250
    if limit <= 700:  return 100 # extent  ≤ 500
    return max(1, int(limit / 5))


def make_axes(
    figsize: tuple[float, float] = (8, 8),
    xlim: tuple[float, float] = (-5, 5),
    ylim: tuple[float, float] = (-5, 5),
    tick_limit: float | None = None,
) -> tuple[plt.Figure, matplotlib.axes.Axes]:
    """Create a styled figure and axes — the canvas before any math appears.

    tick_limit : float | None
        When set, ticks are computed from this value instead of xlim/ylim.
        Use this to keep the grid fixed at a known range (e.g. 10) while
        the view extends slightly further for visual breathing room.
    """
    fig, ax = plt.subplots(figsize=figsize, facecolor=BACKGROUND)
    ax.set_facecolor(BACKGROUND)

    ax.set_xlim(xlim)
    ax.set_ylim(ylim)

    # Ticks from tick_limit when provided, otherwise from the view bounds
    limit_val = tick_limit if tick_limit is not None else max(abs(xlim[0]), xlim[1], abs(ylim[0]), ylim[1])
    step = _nice_step(limit_val)
    max_tick = math.ceil(limit_val / step) * step
    ticks = np.arange(-max_tick, max_tick + 1, step)
    ax.set_xticks(ticks)
    ax.set_yticks(ticks)
    ax.grid(True, color=GRID, linewidth=0.8, linestyle="-", zorder=0)
    ax.set_axisbelow(True)

    # Axis lines through origin
    ax.axhline(0, color=AXIS, linewidth=1.2, zorder=1)
    ax.axvline(0, color=AXIS, linewidth=1.2, zorder=1)

    ax.tick_params(colors=TEXT_DIM, labelsize=9)
    for spine in ax.spines.values():
        spine.set_visible(False)

    ax.set_aspect("equal")

    return fig, ax


def label_near_tip(
    ax: matplotlib.axes.Axes,
    tip_x: float,
    tip_y: float,
    text: str,
    *,
    limit: float,
    color: str,
    push_fraction: float = 0.09,
    label_w_fraction: float = 0.32,
    fontsize: int = 10,
    alpha: float = 1.0,
    zorder: int = 6,
    linespacing: float = 1.6,
    **kwargs,
) -> None:
    """Place a text label just past a vector's arrowhead, always inside the view.

    Uses direction-aware alignment (ha='left' when pointing right, 'right' when
    pointing left) so the near text edge — not the center — clears the shaft.
    Clips the far edge using label_w_fraction so the label never goes off-screen.
    The dark bbox background is always applied.
    """
    mag = math.hypot(tip_x, tip_y)
    if mag < 1e-10:
        return

    cos_a = tip_x / mag
    sin_a = tip_y / mag
    push   = limit * push_fraction
    label_w = limit * label_w_fraction

    ha = "left" if cos_a > 0.05 else ("right" if cos_a < -0.05 else "center")

    if ha == "left":
        lx = float(np.clip(tip_x + cos_a * push, -limit, limit - label_w))
    elif ha == "right":
        lx = float(np.clip(tip_x + cos_a * push, -limit + label_w, limit))
    else:
        lx = float(np.clip(tip_x + cos_a * push, -limit + label_w * 0.5, limit - label_w * 0.5))

    ly = float(np.clip(tip_y + sin_a * push, -limit * 0.88, limit * 0.88))

    ax.text(
        lx, ly, text,
        color=color,
        fontsize=fontsize,
        fontfamily="monospace",
        ha=ha, va="center",
        alpha=alpha,
        zorder=zorder,
        linespacing=linespacing,
        clip_on=True,
        bbox=dict(facecolor=BACKGROUND, edgecolor="none", alpha=0.75, pad=2.5),
        **kwargs,
    )


def style_text(
    ax: matplotlib.axes.Axes,
    x: float,
    y: float,
    text: str,
    color: str | None = None,
    fontsize: int = 11,
    ha: str = "left",
    va: str = "bottom",
) -> None:
    ax.text(
        x, y, text,
        color=color or TEXT,
        fontsize=fontsize,
        ha=ha, va=va,
        fontfamily="monospace",
    )
