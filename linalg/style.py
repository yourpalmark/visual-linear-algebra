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


def configure_canvas(fig: plt.Figure) -> None:
    """Strip ipympl chrome from a figure — toolbar, footer, resize handle, padding.

    Safe to call with any backend; only applies settings when ipympl is active.
    Call immediately after every plt.figure() or plt.subplots() call.
    """
    canvas = fig.canvas
    if not hasattr(canvas, 'toolbar_visible'):
        return
    canvas.header_visible = False
    canvas.toolbar_visible = False
    canvas.footer_visible = False
    canvas.resizable = False
    canvas.layout.padding = '0'
    canvas.layout.margin = '0'
    # toolbar_visible=False uses visibility:hidden (preserves space); display:none removes it
    if hasattr(canvas, 'toolbar'):
        canvas.toolbar.layout.display = 'none'


def style_ax(
    ax: matplotlib.axes.Axes,
    xlim: tuple[float, float] = (-5, 5),
    ylim: tuple[float, float] = (-5, 5),
    tick_limit: float | None = None,
) -> None:
    """Apply the standard grid/axis styling to an existing axes.

    Used by make_axes and by widgets that manage their own figure lifecycle
    (e.g. matplotlib.widgets-based interactive figures that update in-place).
    """
    ax.set_facecolor(BACKGROUND)
    ax.set_xlim(xlim)
    ax.set_ylim(ylim)

    limit_val = tick_limit if tick_limit is not None else max(abs(xlim[0]), xlim[1], abs(ylim[0]), ylim[1])
    step = _nice_step(limit_val)
    max_tick = math.ceil(limit_val / step) * step
    ticks = np.arange(-max_tick, max_tick + 1, step)
    ax.set_xticks(ticks)
    ax.set_yticks(ticks)
    ax.grid(True, color=GRID, linewidth=0.8, linestyle="-", zorder=0)
    ax.set_axisbelow(True)

    ax.axhline(0, color=AXIS, linewidth=1.2, zorder=1)
    ax.axvline(0, color=AXIS, linewidth=1.2, zorder=1)

    ax.tick_params(colors=TEXT_DIM, labelsize=9)
    for spine in ax.spines.values():
        spine.set_visible(False)

    ax.set_aspect("equal")


# ── Figure sizes ──────────────────────────────────────────────────────────────
GRAPH_FIGSIZE        = (8, 8.2)   # 1-row slider widgets
GRAPH_FIGSIZE_2ROW   = (8, 8.5)   # 2-row slider widgets (keeps axes width-constrained)
GRAPH_FIGSIZE_3ROW   = (8, 8.8)   # 3-row slider widgets
GRAPH_FIGSIZE_STATIC = (8, 7.9)   # no embedded controls — used by make_axes()

# ── Axes rect for static graphs (no embedded controls) ────────────────────────
GRAPH_RECT_STATIC = [0.08, 0.07, 0.84, 0.87]   # top≈55 px, bot≈40 px

# ── Dynamic slider layout ─────────────────────────────────────────────────────
# The bottom of the LOWEST slider row is always at _SL_PAD — giving a consistent
# bottom margin regardless of how many rows there are.  Additional rows stack
# upward.  The axes bottom adjusts to stay above the top slider row.
#
# GRAPH_RECT is derived from these constants (n_rows = 1) and kept as a named
# alias so existing code that references it still works.
_SL_H   = 0.030   # height of one slider row (fraction of figure height)
_SL_PAD = 0.045   # y-coordinate of the bottom edge of row 0 (= bottom margin)
_SL_GAP = 0.014   # vertical gap between consecutive slider rows
_SL_AX  = 0.020   # gap from the top of the highest slider row to the axes bottom

_AXES_TOP = 0.950   # 2D axes top fraction (with title)

GRAPH_RECT = [0.08, 0.095, 0.84, 0.855]   # == slider_rect(1), kept for compatibility

TITLE_KW: dict = dict(color=TEXT, fontsize=13, pad=12, fontfamily="monospace")

# ── 3D title and layout constants ─────────────────────────────────────────────
# 3D titles go via fig.text() — ax.set_title() is unreliable on 3D axes.
# Place with:  fig.text(0.5, TITLE_3D_Y, "Title", **TITLE_3D_KW)
TITLE_3D_Y  = 0.965   # y-fraction for fig.text title (va='top' → ~27 px from figure top)
TITLE_3D_KW: dict = dict(ha="center", va="top", color=TEXT, fontsize=13, fontfamily="monospace")

# 3D axes rect parameters — empirically tuned for elev=25, azim=45
_3D_L              = 0.03    # left margin (symmetric right margin = 1 - 0.03 - 0.94 = 0.03)
_3D_W              = 0.94    # axes width
_3D_TOP_TITLE      = 0.930   # axes top when a title is present (10 px gap below title text)
_3D_TOP_NO_TITLE   = 1.000   # axes top when no title (fills to figure top)
_3D_BOT_NO_CTRL    = 0.030   # axes bottom when no slider controls present


def slider_rect(n_rows: int = 1, has_title: bool = True) -> list[float]:
    """Return the 2D axes rect [left, bottom, width, height] for a slider widget.

    n_rows    — number of embedded slider rows (0 = static/no controls)
    has_title — if False, the axes extends higher (no title reserve at top)

    The bottom of the lowest slider is always at _SL_PAD, so the visual bottom
    margin is identical whether there is 1 row or 4.  Use slider_y(row) to get
    the y-coordinate for each slider row.

    Use GRAPH_FIGSIZE for 1-row widgets, GRAPH_FIGSIZE_2ROW for 2-row widgets.
    """
    top = _AXES_TOP if has_title else 0.980
    if n_rows == 0:
        bottom = 0.060
    else:
        bottom = _SL_PAD + n_rows * _SL_H + (n_rows - 1) * _SL_GAP + _SL_AX
    return [0.08, round(bottom, 4), 0.84, round(top - bottom, 4)]


def slider_rect_3d(n_rows: int = 0, has_title: bool = True) -> list[float]:
    """Return a 3D axes rect for a GRAPH_FIGSIZE figure.

    n_rows    — number of embedded slider rows (0 = no controls)
    has_title — controls the top margin (leave room for fig.text title)

    The rect uses small side margins (3 % each) so the 3D box has breathing room
    and is never clipped at the figure edges.  The top extends to _3D_TOP_TITLE
    (with title) or _3D_TOP_NO_TITLE (no title).

    Always use fig.text(0.5, TITLE_3D_Y, title, **TITLE_3D_KW) for 3D titles.
    """
    bottom = _3D_BOT_NO_CTRL if n_rows == 0 else slider_rect(n_rows)[1]
    top = _3D_TOP_TITLE if has_title else _3D_TOP_NO_TITLE
    return [_3D_L, round(bottom, 4), _3D_W, round(top - bottom, 4)]


def slider_y(row: int) -> float:
    """Return the y-coordinate for slider row `row` (row 0 = lowest/first).

    Use with GRAPH_FIGSIZE / GRAPH_FIGSIZE_2ROW figures.  Pass to fig.add_axes():
        fig.add_axes([0.10, slider_y(0), 0.36, 0.030])   # left slider, row 0
        fig.add_axes([0.54, slider_y(0), 0.36, 0.030])   # right slider, row 0
        fig.add_axes([0.10, slider_y(1), 0.36, 0.030])   # left slider, row 1
    """
    return round(_SL_PAD + row * (_SL_H + _SL_GAP), 4)


def make_axes(
    figsize: tuple[float, float] = GRAPH_FIGSIZE_STATIC,
    xlim: tuple[float, float] = (-5, 5),
    ylim: tuple[float, float] = (-5, 5),
    tick_limit: float | None = None,
) -> tuple[plt.Figure, matplotlib.axes.Axes]:
    """Create a styled figure and axes — the canvas before any math appears.

    Uses add_axes() with GRAPH_RECT so every graph has an identical top
    margin and title position, regardless of xlim/ylim/figsize.

    tick_limit : float | None
        When set, ticks are computed from this value instead of xlim/ylim.
        Use this to keep the grid fixed at a known range (e.g. 10) while
        the view extends slightly further for visual breathing room.
    """
    fig = plt.figure(figsize=figsize, facecolor=BACKGROUND)
    configure_canvas(fig)
    ax = fig.add_axes(GRAPH_RECT_STATIC)
    style_ax(ax, xlim, ylim, tick_limit)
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


def seg_label(
    ax: matplotlib.axes.Axes,
    x0: float,
    y0: float,
    x1: float,
    y1: float,
    text: str,
    color: str,
    *,
    side: int = 1,
    pad_fraction: float = 0.05,
    fontsize: int = 11,
    alpha: float = 1.0,
) -> matplotlib.text.Text:
    """Place a label at the midpoint of a vector segment, offset perpendicular to it.

    Like a river carving a canyon — the label sits beside the flow, not in it.
    The dark bbox background occludes the arrow line so the text is always readable.

    side=+1  places the label to the left  of the travel direction (CCW perpendicular).
    side=-1  places the label to the right of the travel direction (CW perpendicular).
    Alternate sides when two paths share a direction to keep labels from stacking.
    """
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    dx, dy = x1 - x0, y1 - y0
    length = max(math.hypot(dx, dy), 1e-9)
    px = -dy / length * side
    py =  dx / length * side
    xlim = ax.get_xlim()
    view = (xlim[1] - xlim[0]) / 2
    pad = view * pad_fraction
    return ax.text(
        mx + px * pad, my + py * pad, text,
        color=color,
        fontsize=fontsize,
        fontfamily="monospace",
        ha="center", va="center",
        alpha=alpha,
        zorder=7,
        clip_on=True,
        bbox=dict(facecolor=BACKGROUND, edgecolor="none", alpha=0.85, pad=3.0),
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
