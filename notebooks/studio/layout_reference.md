---
jupytext:
  text_representation:
    extension: .md
    format_name: myst
    format_version: 0.13
    jupytext_version: 1.19.8
kernelspec:
  display_name: Python 3 (ipykernel)
  language: python
  name: python3
---

# Layout Reference — Studio

Visual verification of all figure layout variants: 2D and 3D, with and without controls.

Run all cells after any change to `GRAPH_FIGSIZE`, `slider_rect`, `slider_rect_3d`, `slider_y`, or title positioning.

| Variant | figsize helper | axes rect helper |
| --- | --- | --- |
| 2D static (no controls) | `make_axes()` | built in |
| 2D 1-row controls | `GRAPH_FIGSIZE` | `slider_rect(1)` |
| 2D 2-row controls | `GRAPH_FIGSIZE_2ROW` | `slider_rect(2)` |
| 2D 3-row controls | `GRAPH_FIGSIZE_3ROW` | `slider_rect(3)` |
| 3D no controls | `GRAPH_FIGSIZE` | `slider_rect_3d(0, has_title=…)` |
| 3D 1-row controls | `GRAPH_FIGSIZE` | `slider_rect_3d(1)` |
| 3D 2-row controls | `GRAPH_FIGSIZE` | `slider_rect_3d(2)` |
| 3D 3-row controls | `GRAPH_FIGSIZE_3ROW` | `slider_rect_3d(3)` |

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
%matplotlib widget

import contextlib
import matplotlib.pyplot as plt
import matplotlib.widgets as mwidgets

from linalg import Vector
from linalg.style import (
    make_axes, style_ax, configure_canvas, label_near_tip,
    PALETTE, TEXT, TEXT_DIM, BACKGROUND, GRID,
    GRAPH_FIGSIZE, GRAPH_FIGSIZE_2ROW, GRAPH_FIGSIZE_3ROW, TITLE_KW, TITLE_3D_KW, TITLE_3D_Y,
    slider_rect, slider_rect_3d, slider_y,
)
plt.rcParams['figure.max_open_warning'] = 0  # suppress: this notebook intentionally opens many figures

_TRACK  = '#2a3540'
_BORDER = '#3a4d5a'
_LIMIT  = 6.3
_TICK   = 6

def _sl(ax, label, color, lo, hi, init, step=1):
    ax.set_facecolor(BACKGROUND)
    for sp in ax.spines.values():
        sp.set_edgecolor(_BORDER); sp.set_linewidth(0.8)
    sl = mwidgets.Slider(ax, label, lo, hi, valinit=init,
                         color=color, track_color=_TRACK, valstep=step, initcolor='none')
    sl.label.set_color(color); sl.label.set_fontfamily('monospace'); sl.label.set_fontsize(10)
    sl.valtext.set_color(TEXT); sl.valtext.set_fontfamily('monospace'); sl.valtext.set_fontsize(10)
    sl.label.set_position((-0.04, 0.5))
    sl.valtext.set_position((1.04, 0.5))
    return sl

_X_COLOR = '#8a5252'  # muted red   — x axis (industry standard)
_Y_COLOR = '#528a65'  # muted green — y axis
_Z_COLOR = '#5265a0'  # muted blue  — z axis

def _3d_setup(ax, limit=5):
    ax.set_facecolor(BACKGROUND)
    ax.disable_mouse_rotation()
    for pane in [ax.xaxis.pane, ax.yaxis.pane, ax.zaxis.pane]:
        pane.fill = False; pane.set_edgecolor(GRID)
    ax.grid(True)
    for axis in [ax.xaxis, ax.yaxis, ax.zaxis]:
        axis._axinfo['grid']['color']     = GRID
        axis._axinfo['grid']['linewidth'] = 0.6
        axis._axinfo['grid']['linestyle'] = '-'
    ax.tick_params(colors=TEXT_DIM, labelsize=8)
    ax.set_xlabel(''); ax.set_ylabel(''); ax.set_zlabel('')
    ax.set_xlim(-limit, limit); ax.set_ylim(-limit, limit); ax.set_zlim(-limit, limit)
    ax.view_init(elev=25, azim=45)
    lbl = limit * 1.08
    for xs, ys, zs, color in [
        ([-limit, limit], [0, 0], [0, 0], _X_COLOR),
        ([0, 0], [-limit, limit], [0, 0], _Y_COLOR),
        ([0, 0], [0, 0], [-limit, limit], _Z_COLOR),
    ]:
        ax.plot(xs, ys, zs, color=color, linewidth=1.2, linestyle='-')
    ax.text(lbl, 0, 0, 'x', color=_X_COLOR, fontsize=11, fontfamily='monospace', ha='center', va='center')
    ax.text(0, lbl, 0, 'y', color=_Y_COLOR, fontsize=11, fontfamily='monospace', ha='center', va='center')
    ax.text(0, 0, lbl, 'z', color=_Z_COLOR, fontsize=11, fontfamily='monospace', ha='center', va='center')
    ax.scatter([0], [0], [0], color=TEXT_DIM, s=25, zorder=9)

print('slider_rect(1) == GRAPH_RECT:', slider_rect(1))
print('slider_rect(2)              :', slider_rect(2))
print('slider_rect_3d(0, title=T)  :', slider_rect_3d(0, True))
print('slider_rect_3d(0, title=F)  :', slider_rect_3d(0, False))
print('slider_rect_3d(1)           :', slider_rect_3d(1))
print('slider_rect_3d(2)           :', slider_rect_3d(2))
print('slider_y(0/1/2)             :', slider_y(0), slider_y(1), slider_y(2))
print('TITLE_3D_Y                  :', TITLE_3D_Y)
```

---
## 2D Graphs

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
# 2D — static, with title  (make_axes — the preferred shorthand for no-control graphs)
fig, ax = make_axes(xlim=(-_LIMIT, _LIMIT), ylim=(-_LIMIT, _LIMIT), tick_limit=_TICK)
v = Vector(3, 4)
ax.annotate('', xy=(v.x, v.y), xytext=(0, 0),
    arrowprops={'arrowstyle': '-|>', 'color': PALETTE[0], 'lw': 2.2, 'mutation_scale': 18},
    annotation_clip=False)
ax.plot([0, v.x], [0, 0], color=PALETTE[0], lw=1.2, ls='--', alpha=0.65)
ax.plot([v.x, v.x], [0, v.y], color=PALETTE[0], lw=1.2, ls='--', alpha=0.65)
ax.scatter([v.x], [v.y], color=PALETTE[0], s=40, zorder=8)
label_near_tip(ax, v.x, v.y, 'v (3, 4)', limit=_LIMIT, color=PALETTE[0])
ax.set_title('2D static — make_axes(), with title', **TITLE_KW)
plt.show()
```

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
# 2D — static, no title  (same as above, just skip set_title)
fig, ax = make_axes(xlim=(-_LIMIT, _LIMIT), ylim=(-_LIMIT, _LIMIT), tick_limit=_TICK)
v = Vector(-2, 5)
ax.annotate('', xy=(v.x, v.y), xytext=(0, 0),
    arrowprops={'arrowstyle': '-|>', 'color': PALETTE[1], 'lw': 2.2, 'mutation_scale': 18},
    annotation_clip=False)
ax.plot([0, v.x], [0, 0], color=PALETTE[1], lw=1.2, ls='--', alpha=0.65)
ax.plot([v.x, v.x], [0, v.y], color=PALETTE[1], lw=1.2, ls='--', alpha=0.65)
ax.scatter([v.x], [v.y], color=PALETTE[1], s=40, zorder=8)
label_near_tip(ax, v.x, v.y, 'v (−2, 5)', limit=_LIMIT, color=PALETTE[1])
# no set_title
plt.show()
```

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
# 2D — 1 row of controls  (GRAPH_FIGSIZE + slider_rect(1))
fig = plt.figure(figsize=GRAPH_FIGSIZE, facecolor=BACKGROUND)
configure_canvas(fig)
ax = fig.add_axes(slider_rect(1))
sl_x = _sl(fig.add_axes([0.10, slider_y(0), 0.34, 0.030]), 'x', PALETTE[0], -6, 6, 3)
sl_y = _sl(fig.add_axes([0.56, slider_y(0), 0.34, 0.030]), 'y', PALETTE[1], -6, 6, 4)

def _draw1(val=None):
    ax.clear()
    style_ax(ax, xlim=(-_LIMIT, _LIMIT), ylim=(-_LIMIT, _LIMIT), tick_limit=_TICK)
    x, y = int(sl_x.val), int(sl_y.val)
    v = Vector(x, y)
    if v.magnitude() > 0.01:
        ax.annotate('', xy=(x, y), xytext=(0, 0),
            arrowprops={'arrowstyle': '-|>', 'color': PALETTE[0], 'lw': 2.2, 'mutation_scale': 18},
            annotation_clip=False)
        ax.plot([0, x], [0, 0], color=PALETTE[0], lw=1.2, ls='--', alpha=0.65)
        ax.plot([x, x], [0, y], color=PALETTE[0], lw=1.2, ls='--', alpha=0.65)
        ax.scatter([x], [y], color=PALETTE[0], s=40, zorder=8)
        label_near_tip(ax, x, y, f'v ({x}, {y})', limit=_LIMIT, color=PALETTE[0])
    ax.set_title('2D — 1 row of controls', **TITLE_KW)
    fig.canvas.draw_idle()

sl_x.on_changed(_draw1); sl_y.on_changed(_draw1)
_draw1()
plt.show()
```

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
# 2D — 2 rows of controls  (GRAPH_FIGSIZE_2ROW + slider_rect(2))
# GRAPH_FIGSIZE_2ROW is taller so the plot area stays width-constrained —
# same title breathing room as 1-row despite the extra slider space.
fig = plt.figure(figsize=GRAPH_FIGSIZE_2ROW, facecolor=BACKGROUND)
configure_canvas(fig)
ax = fig.add_axes(slider_rect(2))
# Row 0 (bottom): vector a
sl_ax = _sl(fig.add_axes([0.10, slider_y(0), 0.34, 0.030]), 'a.x', PALETTE[0], -5, 5,  3)
sl_ay = _sl(fig.add_axes([0.56, slider_y(0), 0.34, 0.030]), 'a.y', PALETTE[0], -5, 5,  1)
# Row 1 (top): vector b
sl_bx = _sl(fig.add_axes([0.10, slider_y(1), 0.34, 0.030]), 'b.x', PALETTE[1], -5, 5, -2)
sl_by = _sl(fig.add_axes([0.56, slider_y(1), 0.34, 0.030]), 'b.y', PALETTE[1], -5, 5,  4)

def _draw2(val=None):
    ax.clear()
    style_ax(ax, xlim=(-_LIMIT, _LIMIT), ylim=(-_LIMIT, _LIMIT), tick_limit=_TICK)
    a = Vector(int(sl_ax.val), int(sl_ay.val))
    b = Vector(int(sl_bx.val), int(sl_by.val))
    for vec, col, lbl in [(a, PALETTE[0], 'a'), (b, PALETTE[1], 'b')]:
        if vec.magnitude() > 0.01:
            ax.annotate('', xy=(vec.x, vec.y), xytext=(0, 0),
                arrowprops={'arrowstyle': '-|>', 'color': col, 'lw': 2.2, 'mutation_scale': 18},
                annotation_clip=False)
            ax.scatter([vec.x], [vec.y], color=col, s=40, zorder=8)
            label_near_tip(ax, vec.x, vec.y, lbl, limit=_LIMIT, color=col)
    ax.set_title('2D — 2 rows of controls', **TITLE_KW)
    fig.canvas.draw_idle()

for sl in [sl_ax, sl_ay, sl_bx, sl_by]: sl.on_changed(_draw2)
_draw2()
plt.show()
```

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
# 2D — 3 rows of controls  (GRAPH_FIGSIZE_3ROW + slider_rect(3))
fig = plt.figure(figsize=GRAPH_FIGSIZE_3ROW, facecolor=BACKGROUND)
configure_canvas(fig)
ax = fig.add_axes(slider_rect(3))
style_ax(ax, xlim=(-_LIMIT, _LIMIT), ylim=(-_LIMIT, _LIMIT), tick_limit=_TICK)

# Row 2 (top, closest to graph): vector a — first parameter
sl_a3x = _sl(fig.add_axes([0.10, slider_y(2), 0.34, 0.030]), 'a.x', PALETTE[0], -5, 5,  3)
sl_a3y = _sl(fig.add_axes([0.56, slider_y(2), 0.34, 0.030]), 'a.y', PALETTE[0], -5, 5,  1)
# Row 1 (middle): vector b
sl_b3x = _sl(fig.add_axes([0.10, slider_y(1), 0.34, 0.030]), 'b.x', PALETTE[1], -5, 5, -2)
sl_b3y = _sl(fig.add_axes([0.56, slider_y(1), 0.34, 0.030]), 'b.y', PALETTE[1], -5, 5,  4)
# Row 0 (bottom): vector c — last parameter
sl_c3x = _sl(fig.add_axes([0.10, slider_y(0), 0.34, 0.030]), 'c.x', PALETTE[2], -5, 5,  1)
sl_c3y = _sl(fig.add_axes([0.56, slider_y(0), 0.34, 0.030]), 'c.y', PALETTE[2], -5, 5, -3)

_art_2d3 = []
def _draw2d3(val=None):
    for a in _art_2d3:
        with contextlib.suppress(ValueError):  # already removed by an earlier redraw
            a.remove()
    _art_2d3.clear()
    for sx, sy, col, lbl in [
        (sl_a3x, sl_a3y, PALETTE[0], 'a'),
        (sl_b3x, sl_b3y, PALETTE[1], 'b'),
        (sl_c3x, sl_c3y, PALETTE[2], 'c'),
    ]:
        v = Vector(int(sx.val), int(sy.val))
        if v.magnitude() > 0.01:
            q = ax.annotate('', xy=(v.x, v.y), xytext=(0, 0),
                arrowprops={'arrowstyle': '-|>', 'color': col, 'lw': 2.2, 'mutation_scale': 18},
                annotation_clip=False)
            s = ax.scatter([v.x], [v.y], color=col, s=40, zorder=8)
            label_near_tip(ax, v.x, v.y, lbl, limit=_LIMIT, color=col)
            _art_2d3.extend([q, s])
    ax.set_title('2D — 3 rows of controls', **TITLE_KW)
    fig.canvas.draw_idle()

for sl in [sl_a3x, sl_a3y, sl_b3x, sl_b3y, sl_c3x, sl_c3y]: sl.on_changed(_draw2d3)
_draw2d3()
plt.show()
```

---
## 3D Graphs

`slider_rect_3d(n_rows, has_title)` — same `slider_y()` positions as 2D, 3 % side margins,
top at `0.93` (with title) or `1.00` (no title).  Title via `fig.text(0.5, TITLE_3D_Y, …, **TITLE_3D_KW)`.

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
# 3D — no controls, no title
fig = plt.figure(figsize=GRAPH_FIGSIZE, facecolor=BACKGROUND)
configure_canvas(fig)
ax = fig.add_axes(slider_rect_3d(0, has_title=False), projection='3d')
_3d_setup(ax, limit=5)
v = Vector(3, 2, 4)
ax.quiver(0, 0, 0, v.x, v.y, v.z, color=PALETTE[0], arrow_length_ratio=0.12, linewidth=2.2)
ax.text(v.x*1.15, v.y*1.15, v.z*1.15, 'v', color=PALETTE[0], fontsize=10, fontfamily='monospace')
plt.show()
```

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
# 3D — no controls, with title
fig = plt.figure(figsize=GRAPH_FIGSIZE, facecolor=BACKGROUND)
configure_canvas(fig)
ax = fig.add_axes(slider_rect_3d(0, has_title=True), projection='3d')
_3d_setup(ax, limit=5)
v = Vector(-2, 4, 3)
ax.quiver(0, 0, 0, v.x, v.y, v.z, color=PALETTE[1], arrow_length_ratio=0.12, linewidth=2.2)
ax.text(v.x*1.15, v.y*1.15, v.z*1.15, 'v', color=PALETTE[1], fontsize=10, fontfamily='monospace')
fig.text(0.5, TITLE_3D_Y, '3D — no controls, with title', **TITLE_3D_KW)
plt.show()
```

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
# 3D — 1 row of controls
fig = plt.figure(figsize=GRAPH_FIGSIZE, facecolor=BACKGROUND)
configure_canvas(fig)
ax = fig.add_axes(slider_rect_3d(1), projection='3d')
_3d_setup(ax, limit=5)
fig.text(0.5, TITLE_3D_Y, '3D — 1 row of controls', **TITLE_3D_KW)

sl_3x = _sl(fig.add_axes([0.10, slider_y(0), 0.34, 0.028]), 'x', PALETTE[0], -5, 5,  3)
sl_3z = _sl(fig.add_axes([0.56, slider_y(0), 0.34, 0.028]), 'z', PALETTE[2], -5, 5,  4)

_art1 = []
def _draw3_1(val=None):
    for a in _art1:
        with contextlib.suppress(ValueError):  # already removed by an earlier redraw
            a.remove()
    _art1.clear()
    v = Vector(int(sl_3x.val), 2, int(sl_3z.val))
    if v.magnitude() > 0.01:
        q = ax.quiver(0,0,0,v.x,v.y,v.z, color=PALETTE[0], arrow_length_ratio=0.12, linewidth=2.2)
        t = ax.text(v.x*1.15, v.y*1.15, v.z*1.15, 'v', color=PALETTE[0], fontsize=10, fontfamily='monospace')
        _art1.extend([q, t])
    fig.canvas.draw_idle()

sl_3x.on_changed(_draw3_1); sl_3z.on_changed(_draw3_1)
_draw3_1()
plt.show()
```

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
# 3D — 2 rows of controls (two vectors a and b)
fig = plt.figure(figsize=GRAPH_FIGSIZE, facecolor=BACKGROUND)
configure_canvas(fig)
ax = fig.add_axes(slider_rect_3d(2), projection='3d')
_3d_setup(ax, limit=5)
fig.text(0.5, TITLE_3D_Y, '3D — 2 rows of controls', **TITLE_3D_KW)

# Row 0 (bottom): vector a
sl_a3x = _sl(fig.add_axes([0.10, slider_y(0), 0.34, 0.028]), 'a.x', PALETTE[0], -5, 5,  3)
sl_a3z = _sl(fig.add_axes([0.56, slider_y(0), 0.34, 0.028]), 'a.z', PALETTE[0], -5, 5,  2)
# Row 1 (top): vector b
sl_b3x = _sl(fig.add_axes([0.10, slider_y(1), 0.34, 0.028]), 'b.x', PALETTE[1], -5, 5, -3)
sl_b3z = _sl(fig.add_axes([0.56, slider_y(1), 0.34, 0.028]), 'b.z', PALETTE[1], -5, 5,  4)

_art2 = []
def _draw3_2(val=None):
    for a in _art2:
        with contextlib.suppress(ValueError):  # already removed by an earlier redraw
            a.remove()
    _art2.clear()
    a = Vector(int(sl_a3x.val), 0, int(sl_a3z.val))
    b = Vector(int(sl_b3x.val), 0, int(sl_b3z.val))
    for vec, col, lbl in [(a, PALETTE[0], 'a'), (b, PALETTE[1], 'b')]:
        if vec.magnitude() > 0.01:
            q = ax.quiver(0,0,0,vec.x,vec.y,vec.z, color=col, arrow_length_ratio=0.12, linewidth=2.2)
            t = ax.text(vec.x*1.15, vec.y*1.15, vec.z*1.15, lbl, color=col, fontsize=10, fontfamily='monospace')
            _art2.extend([q, t])
    fig.canvas.draw_idle()

for sl in [sl_a3x, sl_a3z, sl_b3x, sl_b3z]: sl.on_changed(_draw3_2)
_draw3_2()
plt.show()
```

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
# 3D — 3 rows of controls  (GRAPH_FIGSIZE_3ROW + slider_rect_3d(3))
# x, y, z each on their own row; x closest to graph (top), z at bottom
fig = plt.figure(figsize=GRAPH_FIGSIZE_3ROW, facecolor=BACKGROUND)
configure_canvas(fig)
ax = fig.add_axes(slider_rect_3d(3), projection='3d')
_3d_setup(ax, limit=5)
fig.text(0.5, TITLE_3D_Y, '3D — 3 rows of controls', **TITLE_3D_KW)

# Row 2 (top, closest to graph): x — first parameter
sl_3r_x = _sl(fig.add_axes([0.10, slider_y(2), 0.34, 0.028]), 'x', _X_COLOR, -5, 5, -5)
# Row 1 (middle): y
sl_3r_y = _sl(fig.add_axes([0.10, slider_y(1), 0.34, 0.028]), 'y', _Y_COLOR, -5, 5,  5)
# Row 0 (bottom): z — last parameter
sl_3r_z = _sl(fig.add_axes([0.10, slider_y(0), 0.34, 0.028]), 'z', _Z_COLOR, -5, 5,  5)

_art_3d3 = []
def _draw3d3(val=None):
    for a in _art_3d3:
        with contextlib.suppress(ValueError):  # already removed by an earlier redraw
            a.remove()
    _art_3d3.clear()
    vx, vy, vz = int(sl_3r_x.val), int(sl_3r_y.val), int(sl_3r_z.val)
    v = Vector(vx, vy, vz)
    if v.magnitude() > 0.01:
        q = ax.quiver(0, 0, 0, vx, vy, vz, color=PALETTE[0], arrow_length_ratio=0.12, linewidth=2.2)
        t = ax.text(vx * 1.15, vy * 1.15, vz * 1.15, 'v', color=PALETTE[0], fontsize=10, fontfamily='monospace')
        _art_3d3.extend([q, t])
    fig.canvas.draw_idle()

for sl in [sl_3r_x, sl_3r_y, sl_3r_z]: sl.on_changed(_draw3d3)
_draw3d3()
plt.show()
```
