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

# Overlay Reference — Studio

Visual verification of all overlay variants: text, checkbox, and toggle across 2D and 3D graphs, 1–3 row counts.

Run all cells after any change to `text_overlay`, `checkbox_overlay`, `toggle_overlay`, or the overlay anchor calculation in `linalg/style.py`.

All overlays anchor to the bottom-left gridline intersection. Always pass `view_limit` and `tick_limit` — the anchor formula depends on both.

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
%matplotlib widget

import sys; sys.path.insert(0, '../..')
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.widgets as mwidgets
import mpl_toolkits.mplot3d

from linalg import Vector
from linalg.style import (
    make_axes, style_ax, configure_canvas, label_near_tip,
    PALETTE, TEXT, TEXT_DIM, BACKGROUND, AXIS, GRID,
    GRAPH_FIGSIZE, GRAPH_FIGSIZE_2ROW, GRAPH_FIGSIZE_3ROW, GRAPH_FIGSIZE_STATIC,
    TITLE_KW, TITLE_3D_KW, TITLE_3D_Y,
    slider_rect, slider_rect_3d, slider_y,
    text_overlay, checkbox_overlay, toggle_overlay,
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

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
# Overlay helpers are defined in linalg/style.py and imported in the setup cell above.
# This cell verifies the anchor positions match the bottom gridline for each row count.
import matplotlib.pyplot as _plt_check
import sys; sys.path.insert(0, '..')
from linalg.style import slider_rect, slider_rect_3d, GRAPH_FIGSIZE, GRAPH_FIGSIZE_2ROW, _ovl_anchor, _GRAPH_W_IN
for n in [1, 2]:
    r = slider_rect(n)
    fig_h = [GRAPH_FIGSIZE[1], GRAPH_FIGSIZE_2ROW[1]][n-1]
    offset = (r[3] - _GRAPH_W_IN / fig_h) / 2
    print(f'{n}-row  2D anchor={_ovl_anchor(n)}  3D anchor={_ovl_anchor(n,True)}  centering_offset={offset:.4f}')
```

---
## Overlay Tests

Every overlay anchors to `(slider_rect(n)[0], slider_rect(n)[1])` — the bottom-left corner
of the graph axes in figure fraction. Three helpers: `text_overlay`, `checkbox_overlay`, `toggle_overlay`.
All three take an `is_3d=True` flag for 3D graphs; the only difference is the anchor x (0.03 vs 0.08).

+++

### 2D — Text (1, 2, 3 rows)

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
fig = plt.figure(figsize=GRAPH_FIGSIZE, facecolor=BACKGROUND); configure_canvas(fig)
ax = fig.add_axes(slider_rect(1)); style_ax(ax, xlim=(-6,6), ylim=(-6,6), tick_limit=6)
ax.set_title('Text — 1 row', **TITLE_KW)
_sl(fig.add_axes([0.10, slider_y(0), 0.34, 0.030]), 's', PALETTE[0], -3, 3, 1)
text_overlay(fig, [('(2, 2) * 1.0 = (2.0, 2.0)', TEXT)], 1)
plt.show()
```

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
fig = plt.figure(figsize=GRAPH_FIGSIZE, facecolor=BACKGROUND); configure_canvas(fig)
ax = fig.add_axes(slider_rect(1)); style_ax(ax, xlim=(-6,6), ylim=(-6,6), tick_limit=6)
ax.set_title('Text — 2 rows', **TITLE_KW)
_sl(fig.add_axes([0.10, slider_y(0), 0.34, 0.030]), 's', PALETTE[0], -3, 3, 1)
text_overlay(fig, [('v * s = sv', TEXT_DIM), ('(2, 2) * 1.0 = (2.0, 2.0)', TEXT)], 1)
plt.show()
```

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
fig = plt.figure(figsize=GRAPH_FIGSIZE, facecolor=BACKGROUND); configure_canvas(fig)
ax = fig.add_axes(slider_rect(1)); style_ax(ax, xlim=(-6,6), ylim=(-6,6), tick_limit=6)
ax.set_title('Text — 3 rows', **TITLE_KW)
_sl(fig.add_axes([0.10, slider_y(0), 0.34, 0.030]), 'θ', PALETTE[3], 0, 355, 45, 5)
text_overlay(fig, [
    ('sin θ = 0.707   (y/|v| = 3/4.243)', TEXT_DIM),
    ('cos θ = 0.707   (x/|v| = 3/4.243)', TEXT_DIM),
    ('    θ = 45.00°  (arctan2(3, 3))',    TEXT),
], 1)
plt.show()
```

### 2D — Checkbox (1, 2, 3 rows)

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
fig = plt.figure(figsize=GRAPH_FIGSIZE, facecolor=BACKGROUND); configure_canvas(fig)
ax = fig.add_axes(slider_rect(1)); style_ax(ax, xlim=(-6,6), ylim=(-6,6), tick_limit=6)
ax.set_title('Checkbox — 1 row', **TITLE_KW)
_sl(fig.add_axes([0.10, slider_y(0), 0.34, 0.030]), 'a.x', PALETTE[0], -5, 5, 3)
checkbox_overlay(fig, ['show v̂'], [PALETTE[4]], [False], 1)
plt.show()
```

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
fig = plt.figure(figsize=GRAPH_FIGSIZE_2ROW, facecolor=BACKGROUND); configure_canvas(fig)
ax = fig.add_axes(slider_rect(2)); style_ax(ax, xlim=(-6,6), ylim=(-6,6), tick_limit=6)
ax.set_title('Checkbox — 2 rows', **TITLE_KW)
_sl(fig.add_axes([0.10, slider_y(1), 0.34, 0.030]), 'a.x', PALETTE[0], -5, 5, 3)
_sl(fig.add_axes([0.56, slider_y(1), 0.34, 0.030]), 'a.y', PALETTE[0], -5, 5, 1)
_sl(fig.add_axes([0.10, slider_y(0), 0.34, 0.030]), 'b.x', PALETTE[1], -5, 5, -2)
_sl(fig.add_axes([0.56, slider_y(0), 0.34, 0.030]), 'b.y', PALETTE[1], -5, 5, 3)
checkbox_overlay(fig, ['a + b', 'b + a'], [PALETTE[2], PALETTE[2]], [False, False], 2)
plt.show()
```

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
fig = plt.figure(figsize=GRAPH_FIGSIZE_2ROW, facecolor=BACKGROUND); configure_canvas(fig)
ax = fig.add_axes(slider_rect(2)); style_ax(ax, xlim=(-6,6), ylim=(-6,6), tick_limit=6)
ax.set_title('Checkbox — 3 rows', **TITLE_KW)
_sl(fig.add_axes([0.10, slider_y(1), 0.34, 0.030]), 'a.x', PALETTE[0], -5, 5, 3)
_sl(fig.add_axes([0.56, slider_y(1), 0.34, 0.030]), 'a.y', PALETTE[0], -5, 5, 1)
_sl(fig.add_axes([0.10, slider_y(0), 0.34, 0.030]), 'b.x', PALETTE[1], -5, 5, -2)
_sl(fig.add_axes([0.56, slider_y(0), 0.34, 0.030]), 'b.y', PALETTE[1], -5, 5, 3)
checkbox_overlay(fig,
    ['show a+b', 'show b+a', 'show result'],
    [PALETTE[2], PALETTE[4], PALETTE[2]], [True, False, True], 2)
plt.show()
```

### 2D — Toggle buttons (no text; + 1 row; + 2 rows)

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
fig = plt.figure(figsize=GRAPH_FIGSIZE_2ROW, facecolor=BACKGROUND); configure_canvas(fig)
ax = fig.add_axes(slider_rect(2)); style_ax(ax, xlim=(-4,4), ylim=(-4,4), tick_limit=4)
ax.set_title('Toggle — buttons only', **TITLE_KW)
_sl(fig.add_axes([0.10, slider_y(0), 0.34, 0.030]), 'θ(a)', PALETTE[0], 0, 355, 30, 5)
_sl(fig.add_axes([0.57, slider_y(0), 0.33, 0.030]), 'θ(b)', PALETTE[1], 0, 355, 100, 5)
_sl(fig.add_axes([0.10, slider_y(1), 0.34, 0.030]), '|a|', PALETTE[0], 0.5, 3.0, 1.0, 0.5)
_sl(fig.add_axes([0.56, slider_y(1), 0.34, 0.030]), '|b|', PALETTE[1], 0.5, 3.0, 1.0, 0.5)
toggle_overlay(fig, [('a onto b', True), ('b onto a', False)], [], 2)
plt.show()
```

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
fig = plt.figure(figsize=GRAPH_FIGSIZE_2ROW, facecolor=BACKGROUND); configure_canvas(fig)
ax = fig.add_axes(slider_rect(2)); style_ax(ax, xlim=(-4,4), ylim=(-4,4), tick_limit=4)
ax.set_title('Toggle + 1-row text', **TITLE_KW)
_sl(fig.add_axes([0.10, slider_y(0), 0.34, 0.030]), 'θ(a)', PALETTE[0], 0, 355, 30, 5)
_sl(fig.add_axes([0.57, slider_y(0), 0.33, 0.030]), 'θ(b)', PALETTE[1], 0, 355, 100, 5)
_sl(fig.add_axes([0.10, slider_y(1), 0.34, 0.030]), '|a|', PALETTE[0], 0.5, 3.0, 1.0, 0.5)
_sl(fig.add_axes([0.56, slider_y(1), 0.34, 0.030]), '|b|', PALETTE[1], 0.5, 3.0, 1.0, 0.5)
toggle_overlay(fig, [('a onto b', True), ('b onto a', False)],
               [('a · b = 1.50 × 2.00 = 3.00', TEXT)], 2)
plt.show()
```

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
fig = plt.figure(figsize=GRAPH_FIGSIZE_2ROW, facecolor=BACKGROUND); configure_canvas(fig)
ax = fig.add_axes(slider_rect(2)); style_ax(ax, xlim=(-4,4), ylim=(-4,4), tick_limit=4)
ax.set_title('Toggle + 2-row text', **TITLE_KW)
_sl(fig.add_axes([0.10, slider_y(0), 0.34, 0.030]), 'θ(a)', PALETTE[0], 0, 355, 30, 5)
_sl(fig.add_axes([0.57, slider_y(0), 0.33, 0.030]), 'θ(b)', PALETTE[1], 0, 355, 100, 5)
_sl(fig.add_axes([0.10, slider_y(1), 0.34, 0.030]), '|a|', PALETTE[0], 0.5, 3.0, 1.0, 0.5)
_sl(fig.add_axes([0.56, slider_y(1), 0.34, 0.030]), '|b|', PALETTE[1], 0.5, 3.0, 1.0, 0.5)
toggle_overlay(fig, [('a onto b', True), ('b onto a', False)],
               [('dot product = shadow × |b|', TEXT_DIM),
                ('a · b = 1.50 × 2.00 = 3.00', TEXT)], 2)
plt.show()
```

### 3D — Same overlays with `is_3d=True`

Anchor x shifts to `slider_rect_3d(n)[0]` = 0.03. All sizing and helper logic is identical.

+++

#### Text

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
fig = plt.figure(figsize=GRAPH_FIGSIZE, facecolor=BACKGROUND); configure_canvas(fig)
ax = fig.add_axes(slider_rect_3d(1), projection='3d')
_3d_setup(ax, limit=4); fig.text(0.5, TITLE_3D_Y, '3D text — 1 row', **TITLE_3D_KW)
_sl(fig.add_axes([0.10, slider_y(0), 0.34, 0.028]), 'x', _X_COLOR, -5, 5, 3)
text_overlay(fig, [('|v| = 5.385', TEXT)], 1, is_3d=True)
plt.show()
```

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
fig = plt.figure(figsize=GRAPH_FIGSIZE, facecolor=BACKGROUND); configure_canvas(fig)
ax = fig.add_axes(slider_rect_3d(1), projection='3d')
_3d_setup(ax, limit=4); fig.text(0.5, TITLE_3D_Y, '3D text — 2 rows', **TITLE_3D_KW)
_sl(fig.add_axes([0.10, slider_y(0), 0.34, 0.028]), 'x', _X_COLOR, -5, 5, 3)
text_overlay(fig, [('v = (3, 2, 4)', TEXT_DIM), ('|v| = 5.385', TEXT)], 1, is_3d=True)
plt.show()
```

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
fig = plt.figure(figsize=GRAPH_FIGSIZE, facecolor=BACKGROUND); configure_canvas(fig)
ax = fig.add_axes(slider_rect_3d(1), projection='3d')
_3d_setup(ax, limit=4); fig.text(0.5, TITLE_3D_Y, '3D text — 3 rows', **TITLE_3D_KW)
_sl(fig.add_axes([0.10, slider_y(0), 0.34, 0.028]), 'x', _X_COLOR, -5, 5, 3)
text_overlay(fig, [
    ('x = 3.0', '#d45050'), ('y = 2.0', '#50b070'), ('z = 4.0', '#5070d4')
], 1, is_3d=True)
plt.show()
```

#### Checkbox

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
fig = plt.figure(figsize=GRAPH_FIGSIZE, facecolor=BACKGROUND); configure_canvas(fig)
ax = fig.add_axes(slider_rect_3d(1), projection='3d')
_3d_setup(ax, limit=4); fig.text(0.5, TITLE_3D_Y, '3D checkbox — 1 row', **TITLE_3D_KW)
_sl(fig.add_axes([0.10, slider_y(0), 0.34, 0.028]), 'x', _X_COLOR, -5, 5, 3)
checkbox_overlay(fig, ['show shadow'], [PALETTE[4]], [False], 1, is_3d=True)
plt.show()
```

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
fig = plt.figure(figsize=GRAPH_FIGSIZE_2ROW, facecolor=BACKGROUND); configure_canvas(fig)
ax = fig.add_axes(slider_rect_3d(2), projection='3d')
_3d_setup(ax, limit=4); fig.text(0.5, TITLE_3D_Y, '3D checkbox — 2 rows', **TITLE_3D_KW)
_sl(fig.add_axes([0.10, slider_y(1), 0.34, 0.028]), 'a.x', PALETTE[0], -5, 5, 3)
_sl(fig.add_axes([0.56, slider_y(1), 0.34, 0.028]), 'a.y', PALETTE[0], -5, 5, 1)
_sl(fig.add_axes([0.10, slider_y(0), 0.34, 0.028]), 'b.x', PALETTE[1], -5, 5,-2)
_sl(fig.add_axes([0.56, slider_y(0), 0.34, 0.028]), 'b.y', PALETTE[1], -5, 5, 3)
checkbox_overlay(fig, ['show a', 'show b'], [PALETTE[0], PALETTE[1]], [True,True], 2, is_3d=True)
plt.show()
```

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
fig = plt.figure(figsize=GRAPH_FIGSIZE_2ROW, facecolor=BACKGROUND); configure_canvas(fig)
ax = fig.add_axes(slider_rect_3d(2), projection='3d')
_3d_setup(ax, limit=4); fig.text(0.5, TITLE_3D_Y, '3D checkbox — 3 rows', **TITLE_3D_KW)
_sl(fig.add_axes([0.10, slider_y(1), 0.34, 0.028]), 'a.x', PALETTE[0], -5, 5, 3)
_sl(fig.add_axes([0.56, slider_y(1), 0.34, 0.028]), 'a.y', PALETTE[0], -5, 5, 1)
_sl(fig.add_axes([0.10, slider_y(0), 0.34, 0.028]), 'b.x', PALETTE[1], -5, 5,-2)
_sl(fig.add_axes([0.56, slider_y(0), 0.34, 0.028]), 'b.y', PALETTE[1], -5, 5, 3)
checkbox_overlay(fig, ['show x guide','show y guide','show z guide'], ['#d45050','#50b070','#5070d4'], [True,True,True], 2, is_3d=True)
plt.show()
```

#### Toggle

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
fig = plt.figure(figsize=GRAPH_FIGSIZE, facecolor=BACKGROUND); configure_canvas(fig)
ax = fig.add_axes(slider_rect_3d(1), projection='3d')
_3d_setup(ax, limit=4); fig.text(0.5, TITLE_3D_Y, '3D toggle — buttons only', **TITLE_3D_KW)
_sl(fig.add_axes([0.10, slider_y(0), 0.34, 0.028]), 'x', _X_COLOR, -5, 5, 3)
toggle_overlay(fig, [('xz plane', True), ('yz plane', False)], [], 1, is_3d=True)
plt.show()
```

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
fig = plt.figure(figsize=GRAPH_FIGSIZE_2ROW, facecolor=BACKGROUND); configure_canvas(fig)
ax = fig.add_axes(slider_rect_3d(2), projection='3d')
_3d_setup(ax, limit=4); fig.text(0.5, TITLE_3D_Y, '3D toggle + 1 row', **TITLE_3D_KW)
_sl(fig.add_axes([0.10, slider_y(1), 0.34, 0.028]), 'a.x', PALETTE[0], -5, 5, 3)
_sl(fig.add_axes([0.56, slider_y(1), 0.34, 0.028]), 'a.y', PALETTE[0], -5, 5, 1)
_sl(fig.add_axes([0.10, slider_y(0), 0.34, 0.028]), 'b.x', PALETTE[1], -5, 5,-2)
_sl(fig.add_axes([0.56, slider_y(0), 0.34, 0.028]), 'b.y', PALETTE[1], -5, 5, 3)
toggle_overlay(fig, [('a onto b', True), ('b onto a', False)], [('a · b = 3.00', TEXT)], 2, is_3d=True)
plt.show()
```

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
fig = plt.figure(figsize=GRAPH_FIGSIZE_2ROW, facecolor=BACKGROUND); configure_canvas(fig)
ax = fig.add_axes(slider_rect_3d(2), projection='3d')
_3d_setup(ax, limit=4); fig.text(0.5, TITLE_3D_Y, '3D toggle + 2 rows', **TITLE_3D_KW)
_sl(fig.add_axes([0.10, slider_y(1), 0.34, 0.028]), 'a.x', PALETTE[0], -5, 5, 3)
_sl(fig.add_axes([0.56, slider_y(1), 0.34, 0.028]), 'a.y', PALETTE[0], -5, 5, 1)
_sl(fig.add_axes([0.10, slider_y(0), 0.34, 0.028]), 'b.x', PALETTE[1], -5, 5,-2)
_sl(fig.add_axes([0.56, slider_y(0), 0.34, 0.028]), 'b.y', PALETTE[1], -5, 5, 3)
toggle_overlay(fig, [('a onto b', True), ('b onto a', False)], [('dot = shadow × |b|', TEXT_DIM), ('a · b = 1.50 × 2.00 = 3.00', TEXT)], 2, is_3d=True)
plt.show()
```
