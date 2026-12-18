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

# Lesson 2: Span, Linear Combinations, and Basis Vectors
### What can a set of vectors reach?

---

## From one vector to many

In Lesson 1, a vector was a single arrow: direction and magnitude. You learned to scale it, measure it, and normalise it.

But linear algebra isn't really about *one* vector. It's about what sets of vectors can do *together*. Two arrows, pointing different ways: how far can they reach? What region of space can they fill?

That question (*what can a set of vectors reach?*) is the whole subject of this lesson. The answer introduces three of the most important ideas in linear algebra: **linear combinations**, **span**, and **basis vectors**.

---

## Setup

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
%matplotlib widget
import sys; print(sys.version)

import numpy as np
import matplotlib.pyplot as plt
from linalg import Vector
from linalg.style import (
    make_axes, style_ax, configure_canvas, seg_label,
    text_overlay, make_slider,
    PALETTE, TEXT, TEXT_DIM, BACKGROUND,
    GRAPH_FIGSIZE, GRAPH_FIGSIZE_2ROW, TITLE_KW,
    slider_rect, slider_y,
)
```

---

## 1. Vector addition - combining two arrows

Two rivers merge. The water keeps moving, not in either of the original directions, but in a *combined* direction determined by both. The resulting current is stronger where they agree, deflected where they don't. The merged flow is the sum of the two upstream currents.

That is vector addition.

**The tip-to-tail rule:** place the tail of **b** at the tip of **a**. The sum **a + b** is the straight arrow from the origin to where **b**'s tip now sits. You walk along **a**, then walk along **b**; the shortcut from start to finish is **a + b**.

Algebraically, it is the simplest operation imaginable: add the components.

$$\mathbf{a} + \mathbf{b} = (a_x + b_x,\ a_y + b_y)$$

For example: $(2, 1) + (-1, 3) = (1, 4)$.

Order doesn't matter: **a + b = b + a**. Placing **a** at the tip of **b** traces a parallelogram, and both diagonals meet at the same result.

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
# Static tip-to-tail diagram: a = (2, 1), b = (-1, 3), a+b = (1, 4)
_a = Vector(2, 1)
_b = Vector(-1, 3)
_r = _a + _b   # Vector.__add__ - adds component-wise

fig_tt, ax_tt = make_axes(
    xlim=(-4.2, 4.2), ylim=(-4.2, 4.2), tick_limit=4,
)

# a from origin (solid, gold)
ax_tt.annotate('', xy=(_a.x, _a.y), xytext=(0, 0),
    arrowprops={'arrowstyle': '-|>', 'color': PALETTE[0], 'lw': 2.5, 'mutation_scale': 18},
    annotation_clip=False)
# b placed at tip of a (dashed - a moved copy)
ax_tt.annotate('', xy=(_r.x, _r.y), xytext=(_a.x, _a.y),
    # linestyle passes through arrowprops to FancyArrowPatch - draws the shaft as dashed
    arrowprops={'arrowstyle': '-|>', 'color': PALETTE[1], 'lw': 1.5, 'mutation_scale': 16,
                'linestyle': 'dashed'},
    annotation_clip=False)
# a+b from origin (solid, terracotta)
ax_tt.annotate('', xy=(_r.x, _r.y), xytext=(0, 0),
    arrowprops={'arrowstyle': '-|>', 'color': PALETTE[2], 'lw': 2.5, 'mutation_scale': 18},
    annotation_clip=False)

seg_label(ax_tt, 0, 0, _a.x, _a.y, 'a', PALETTE[0], side=1)
seg_label(ax_tt, _a.x, _a.y, _r.x, _r.y, 'b', PALETTE[1], side=-1)
seg_label(ax_tt, 0, 0, _r.x, _r.y, 'a+b', PALETTE[2], side=-1)

ax_tt.scatter([0], [0], color=TEXT_DIM, s=25, zorder=5)
ax_tt.set_title('Vector addition - tip to tail', **TITLE_KW)
plt.show()
```

### Play with it - drag the sliders

Things to notice:
- **Move a to (0, 0):** a+b collapses to b. Adding the zero vector changes nothing.
- **Set b = −a:** the sum is the zero vector. The two arrows cancel.
- **Swap a and b:** the result is the same. Addition is commutative: **a + b = b + a**.

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
_LIMIT_ADD = 6
_VIEW_ADD  = _LIMIT_ADD * 1.05

fig_add = plt.figure(figsize=GRAPH_FIGSIZE_2ROW, facecolor=BACKGROUND)
configure_canvas(fig_add)
ax_add = fig_add.add_axes(slider_rect(2))

# Row 1 (top, closest to graph): vector a
sl_ax = make_slider(fig_add.add_axes([0.10, slider_y(1), 0.34, 0.030]), 'a.x', PALETTE[0], -5, 5, 2)
sl_ay = make_slider(fig_add.add_axes([0.56, slider_y(1), 0.34, 0.030]), 'a.y', PALETTE[0], -5, 5, 1)
# Row 0 (bottom): vector b
sl_bx = make_slider(fig_add.add_axes([0.10, slider_y(0), 0.34, 0.030]), 'b.x', PALETTE[1], -5, 5, -1)
sl_by = make_slider(fig_add.add_axes([0.56, slider_y(0), 0.34, 0.030]), 'b.y', PALETTE[2], -5, 5, 3)

# Overlay created once - widest expected strings set the box size
_, [t_a, t_b, t_r] = text_overlay(
    fig_add,
    [('a    = ( 2,  1)', PALETTE[0]),
     ('b    = (-1,  3)', PALETTE[1]),
     ('a+b  = ( 1,  4)', PALETTE[2])],
    2, view_limit=_VIEW_ADD, tick_limit=_LIMIT_ADD,
)

def draw_add(val=None):
    ax_add.clear()
    style_ax(ax_add, xlim=(-_VIEW_ADD, _VIEW_ADD), ylim=(-_VIEW_ADD, _VIEW_ADD), tick_limit=_LIMIT_ADD)

    ax_, ay_ = sl_ax.val, sl_ay.val
    bx_, by_ = sl_bx.val, sl_by.val
    rx, ry   = ax_ + bx_, ay_ + by_

    a_zero = abs(ax_) < 0.01 and abs(ay_) < 0.01
    b_zero = abs(bx_) < 0.01 and abs(by_) < 0.01
    r_zero = abs(rx)  < 0.01 and abs(ry)  < 0.01

    # a from origin (solid)
    if not a_zero:
        ax_add.annotate('', xy=(ax_, ay_), xytext=(0.0, 0.0),
            arrowprops={'arrowstyle': '-|>', 'color': PALETTE[0], 'lw': 2.5, 'mutation_scale': 18},
            annotation_clip=False)
        seg_label(ax_add, 0, 0, ax_, ay_, 'a', PALETTE[0], side=1)

    # b at tip of a (dashed - moved copy)
    if not b_zero:
        ax_add.annotate('', xy=(rx, ry), xytext=(ax_, ay_),
            arrowprops={'arrowstyle': '-|>', 'color': PALETTE[1], 'lw': 1.5, 'mutation_scale': 16,
                        'linestyle': 'dashed'},
            annotation_clip=False)
        seg_label(ax_add, ax_, ay_, rx, ry, 'b', PALETTE[1], side=-1)

    # a+b from origin (solid)
    if not r_zero:
        ax_add.annotate('', xy=(rx, ry), xytext=(0.0, 0.0),
            arrowprops={'arrowstyle': '-|>', 'color': PALETTE[2], 'lw': 2.5, 'mutation_scale': 18},
            annotation_clip=False)
        seg_label(ax_add, 0, 0, rx, ry, 'a+b', PALETTE[2], side=-1)

    ax_add.scatter([0], [0], color=TEXT_DIM, s=20, zorder=5)

    t_a.set_text(f'a    = ({ax_:g}, {ay_:g})')
    t_b.set_text(f'b    = ({bx_:g}, {by_:g})')
    t_r.set_text(f'a+b  = ({rx:g}, {ry:g})')

    ax_add.set_title('Vector addition - tip to tail', **TITLE_KW)
    ax_add.set_xlim(-_VIEW_ADD, _VIEW_ADD)
    ax_add.set_ylim(-_VIEW_ADD, _VIEW_ADD)
    fig_add.canvas.draw_idle()

sl_ax.on_changed(draw_add); sl_ay.on_changed(draw_add)
sl_bx.on_changed(draw_add); sl_by.on_changed(draw_add)
draw_add()
plt.show()
```

<details>
<summary><b>💻 Under the hood: how <code style="font-family:monospace;font-size:0.9em;">a + b</code> works</b></summary>
<div style="padding:4px 0 4px 16px;"><p style="font-weight:600;font-size:14px;color:#b8860b;margin:16px 0 4px 0;">Vector.__add__ - component-wise addition</p><p style="margin:4px 0 10px 0;line-height:1.7;">When you write <code style="font-family:monospace;font-size:0.9em;">a + b</code>, Python calls <code style="font-family:monospace;font-size:0.9em;">a.__add__(b)</code> - which is <code style="font-family:monospace;font-size:0.9em;">Vector.__add__(a, b)</code>. It adds the <code style="font-family:monospace;font-size:0.9em;">_data</code> arrays element-by-element and returns a new Vector:</p><pre style="background:#1a2228;color:#c8d8e0;padding:12px 16px;border-left:3px solid #c8a800;border-radius:0 6px 6px 0;font-size:12px;line-height:1.6;overflow-x:auto;font-family:monospace;">def __add__(self, other: Vector) -&gt; Vector:
    self._check_dims(other)        # must be the same dimension
    return Vector(&#42;(self._data + other._data))
    #              ^^ NumPy adds arrays element-by-element:
    #                 [2., 1.] + [-1., 3.] = [1., 4.]
    #              &#42;  unpacks the result into separate arguments:
    #                 Vector(&#42;(array([1., 4.]))) → Vector(1.0, 4.0)</pre><p style="font-weight:600;font-size:14px;color:#b8860b;margin:16px 0 4px 0;">The tip-to-tail picture in code</p><p style="margin:4px 0 10px 0;line-height:1.7;">The dashed arrow in the widget starts at <code style="font-family:monospace;font-size:0.9em;">(a.x, a.y)</code> and ends at <code style="font-family:monospace;font-size:0.9em;">(a.x + b.x, a.y + b.y)</code>. That is the same as placing b's tail at a's tip. The solid result arrow starts at the origin and ends at the same point:</p><pre style="background:#1a2228;color:#c8d8e0;padding:12px 16px;border-left:3px solid #c8a800;border-radius:0 6px 6px 0;font-size:12px;line-height:1.6;overflow-x:auto;font-family:monospace;">a = Vector(2, 1)     # tail=(0,0), tip=(2,1)
b = Vector(-1, 3)    # tail=(0,0), tip=(-1,3) at origin
r = a + b            # → Vector(1, 4)

&#35; tip-to-tail: b moved so its tail is at a's tip
&#35; b moved tip = (2 + -1, 1 + 3) = (1, 4)  ← same as r</pre></div>
</details>

+++

---

## 2. Linear combinations - the recipe

A mixing board in a recording studio has dozens of faders, each one controlling the volume of a different instrument. The final sound you hear is the blend, each track scaled by its fader, then summed. Turn up the bass, turn down the treble, and you get a different mix. But it is always a *scaled sum* of the individual tracks.

That is a **linear combination**.

Given vectors $\mathbf{v_1}$ and $\mathbf{v_2}$, and scalars $c_1$ and $c_2$:

$$c_1\,\mathbf{v_1} + c_2\,\mathbf{v_2}$$

> **In plain terms:** scale each vector, then add the results. The scalars are the "recipe," how much of each ingredient.

You already know both ingredients from Lesson 1:
- **Scaling:** $c_1 \mathbf{v_1}$ stretches, shrinks, or reverses $\mathbf{v_1}$
- **Addition:** adds the scaled vectors tip-to-tail

A linear combination is just scaling and addition, used together. That combination, so simple it barely feels like an operation, is the single most important idea in all of linear algebra. Everything else is a consequence of it.

For $\mathbf{v_1} = (2, 1)$, $\mathbf{v_2} = (-1, 2)$, $c_1 = 2$, $c_2 = 3$:

$$2\,(2, 1) + 3\,(-1, 2) = (4, 2) + (-3, 6) = (1, 8)$$

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
# v1 = (2, 1), v2 = (-1, 2)  - fixed throughout this section
v1 = Vector(2, 1)
v2 = Vector(-1, 2)
c1, c2 = 2, 3

lc = v1 * c1 + v2 * c2   # scale then add
print(f"v1 = {v1}")
print(f"v2 = {v2}")
print()
print(f"c1 = {c1},  c2 = {c2}")
print(f"c1·v1        = {v1 * c1}")
print(f"c2·v2        = {v2 * c2}")
print(f"c1·v1 + c2·v2 = {lc}")
```

### Play with it

Drag the scalars. Notice:
- **c₁ = 1, c₂ = 0:** the result is just v₁. Zero contribution from v₂.
- **c₁ = 0, c₂ = 1:** the result is just v₂.
- **c₁ = c₂ = 0:** the result is the zero vector, regardless of what v₁ and v₂ are.
- **Both negative:** the result points into the opposite quadrant.
- **Try to hit (0, 5):** what values of c₁ and c₂ reach it?

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
# v1 and v2 are fixed; sliders control the scalars c1, c2
_V1 = Vector(2, 1)
_V2 = Vector(-1, 2)
_LIMIT_LC = 8
_VIEW_LC  = _LIMIT_LC * 1.05

fig_lc = plt.figure(figsize=GRAPH_FIGSIZE, facecolor=BACKGROUND)
configure_canvas(fig_lc)
ax_lc = fig_lc.add_axes(slider_rect(1))

sl_c1 = make_slider(fig_lc.add_axes([0.10, slider_y(0), 0.34, 0.030]),
                    'c₁', PALETTE[0], -4, 4, 2, step=0.5)
sl_c2 = make_slider(fig_lc.add_axes([0.56, slider_y(0), 0.34, 0.030]),
                    'c₂', PALETTE[1], -4, 4, 1, step=0.5)

_, [t_sv1, t_sv2, t_res] = text_overlay(
    fig_lc,
    [('c₁·v₁ = ( 4.0,  2.0)', PALETTE[0]),
     ('c₂·v₂ = (-1.0,  2.0)', PALETTE[1]),
     ('result = ( 3.0,  4.0)', PALETTE[2])],
    1, view_limit=_VIEW_LC, tick_limit=_LIMIT_LC,
)

def draw_lc(val=None):
    ax_lc.clear()
    style_ax(ax_lc, xlim=(-_VIEW_LC, _VIEW_LC), ylim=(-_VIEW_LC, _VIEW_LC), tick_limit=_LIMIT_LC)

    c1 = sl_c1.val
    c2 = sl_c2.val
    sv1 = _V1 * c1
    sv2 = _V2 * c2
    res = sv1 + sv2

    # v1, v2 as faint reference arrows (unit appearance)
    ax_lc.annotate('', xy=(_V1.x, _V1.y), xytext=(0, 0),
        arrowprops={'arrowstyle': '-|>', 'color': PALETTE[0], 'lw': 1.5, 'mutation_scale': 14,
                    'alpha': 0.3},
        annotation_clip=False)
    ax_lc.annotate('', xy=(_V2.x, _V2.y), xytext=(0, 0),
        arrowprops={'arrowstyle': '-|>', 'color': PALETTE[1], 'lw': 1.5, 'mutation_scale': 14,
                    'alpha': 0.3},
        annotation_clip=False)
    ax_lc.text(_V1.x * 1.12, _V1.y + 0.2, 'v₁', color=PALETTE[0], fontsize=9,
        fontfamily='monospace', alpha=0.35)
    ax_lc.text(_V2.x - 0.4, _V2.y * 1.1 + 0.1, 'v₂', color=PALETTE[1], fontsize=9,
        fontfamily='monospace', alpha=0.35)

    # c1·v1 from origin (solid)
    if sv1.magnitude() > 0.05:
        ax_lc.annotate('', xy=(sv1.x, sv1.y), xytext=(0, 0),
            arrowprops={'arrowstyle': '-|>', 'color': PALETTE[0], 'lw': 2.5, 'mutation_scale': 18},
            annotation_clip=False)
        seg_label(ax_lc, 0, 0, sv1.x, sv1.y, 'c₁v₁', PALETTE[0], side=1)

    # c2·v2 at tip of c1·v1 (dashed - moved copy)
    if sv2.magnitude() > 0.05:
        ax_lc.annotate('', xy=(res.x, res.y), xytext=(sv1.x, sv1.y),
            arrowprops={'arrowstyle': '-|>', 'color': PALETTE[1], 'lw': 1.5, 'mutation_scale': 16,
                        'linestyle': 'dashed'},
            annotation_clip=False)
        seg_label(ax_lc, sv1.x, sv1.y, res.x, res.y, 'c₂v₂', PALETTE[1], side=-1)

    # result from origin (solid, terracotta)
    if res.magnitude() > 0.05:
        ax_lc.annotate('', xy=(res.x, res.y), xytext=(0, 0),
            arrowprops={'arrowstyle': '-|>', 'color': PALETTE[2], 'lw': 2.5, 'mutation_scale': 18},
            annotation_clip=False)
        seg_label(ax_lc, 0, 0, res.x, res.y, 'result', PALETTE[2], side=-1)

    ax_lc.scatter([0], [0], color=TEXT_DIM, s=20, zorder=5)

    t_sv1.set_text(f'c₁·v₁ = ({sv1.x:g}, {sv1.y:g})')
    t_sv2.set_text(f'c₂·v₂ = ({sv2.x:g}, {sv2.y:g})')
    t_res.set_text(f'result = ({res.x:g}, {res.y:g})')

    ax_lc.set_title(f'Linear combination - {c1:g}·v₁ + {c2:g}·v₂', **TITLE_KW)
    ax_lc.set_xlim(-_VIEW_LC, _VIEW_LC)
    ax_lc.set_ylim(-_VIEW_LC, _VIEW_LC)
    fig_lc.canvas.draw_idle()

sl_c1.on_changed(draw_lc)
sl_c2.on_changed(draw_lc)
draw_lc()
plt.show()
```

<details>
<summary><b>💻 Under the hood: how <code style="font-family:monospace;font-size:0.9em;">v1 * c1 + v2 * c2</code> works</b></summary>
<div style="padding:4px 0 4px 16px;"><p style="font-weight:600;font-size:14px;color:#b8860b;margin:16px 0 4px 0;">Scaling: __mul__ and __rmul__</p><p style="margin:4px 0 10px 0;line-height:1.7;"><code style="font-family:monospace;font-size:0.9em;">v1 * c1</code> calls <code style="font-family:monospace;font-size:0.9em;">v1.__mul__(c1)</code> - scales every component. <code style="font-family:monospace;font-size:0.9em;">c1 * v1</code> calls <code style="font-family:monospace;font-size:0.9em;">v1.__rmul__(c1)</code> - the <code style="font-family:monospace;font-size:0.9em;">r</code> prefix means "right multiply", invoked when the scalar is on the left. Both do the same thing:</p><pre style="background:#1a2228;color:#c8d8e0;padding:12px 16px;border-left:3px solid #c8a800;border-radius:0 6px 6px 0;font-size:12px;line-height:1.6;overflow-x:auto;font-family:monospace;">def __mul__(self, scalar: float) -&gt; Vector:
    return Vector(&#42;(self._data &#42; scalar))
    # NumPy scalar multiplication: [2., 1.] &#42; 2.0 = [4., 2.]

def __rmul__(self, scalar: float) -&gt; Vector:
    return self.__mul__(scalar)   # same operation, both orderings</pre><p style="font-weight:600;font-size:14px;color:#b8860b;margin:16px 0 4px 0;">Addition: __add__ chains straight onto the result</p><p style="margin:4px 0 10px 0;line-height:1.7;"><code style="font-family:monospace;font-size:0.9em;">v1 * c1 + v2 * c2</code> is evaluated left to right: scale <code style="font-family:monospace;font-size:0.9em;">v1</code>, scale <code style="font-family:monospace;font-size:0.9em;">v2</code>, then add the two resulting Vectors. The addition calls <code style="font-family:monospace;font-size:0.9em;">Vector.__add__</code> on the two scaled results - the same function from Section 1.</p><pre style="background:#1a2228;color:#c8d8e0;padding:12px 16px;border-left:3px solid #c8a800;border-radius:0 6px 6px 0;font-size:12px;line-height:1.6;overflow-x:auto;font-family:monospace;">sv1 = v1 &#42; 2      # Vector(4.0, 2.0)
sv2 = v2 &#42; 3      # Vector(-3.0, 6.0)
res = sv1 + sv2   # Vector(1.0, 8.0)

&#35; Python evaluates  v1 &#42; c1 + v2 &#42; c2  as:
&#35;   (v1.__mul__(c1)).__add__(v2.__mul__(c2))</pre></div>
</details>

+++

---

## 3. Span - the space of all reachable points

A single vector defines a line. Scale it by 0: you're at the origin. Scale by 1: at the tip. Scale by −2: twice as far in the opposite direction. Every scalar gives a different point, but they all lie on the same line through the origin.

Add a second vector, pointing a different way. Now you can reach off that line, by stepping along $\mathbf{v_1}$ some amount, and then stepping along $\mathbf{v_2}$ some amount. Together, two independent vectors can reach *every point in the 2D plane*.

The **span** of a set of vectors is the collection of all reachable points:

$$\text{span}\{\mathbf{v_1}, \mathbf{v_2}\} = \{\, c_1 \mathbf{v_1} + c_2 \mathbf{v_2} \;:\; c_1, c_2 \in \mathbb{R} \,\}$$

> **In plain terms:** every possible linear combination, as the scalars range over all real numbers.

The widget below makes this geometric. The two coloured families of lines are the "grid lines" of the span - each family is a set of parallel lines, one for each fixed value of one scalar while the other varies. Together they tile the plane (or collapse to a line, if the vectors are dependent - try it).

### Play with it

- **Default** ($\mathbf{v_2} = (-1, 2)$): the lines form a grid that covers the whole plane. Every point is reachable.
- **Set $\mathbf{v_2}$ parallel to $\mathbf{v_1} = (3, 1)$:** try $\mathbf{v_2} = (-3, -1)$ (slider range is ±5, so use the negative scalar multiple). The two families of lines collapse onto each other: span is just a line.
- **Zero $\mathbf{v_2}$:** only $\mathbf{v_1}$'s lines remain. Span is a line.

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
# v1 is fixed; v2 is user-controlled.
# Grid lines show all points reachable by c1*v1 + c2*v2.
_V1_SP   = np.array([3.0, 1.0])   # fixed basis direction
_LIMIT_SP = 6
_VIEW_SP  = _LIMIT_SP * 1.05

fig_sp = plt.figure(figsize=GRAPH_FIGSIZE, facecolor=BACKGROUND)
configure_canvas(fig_sp)
ax_sp = fig_sp.add_axes(slider_rect(1))

sl_sp_x = make_slider(fig_sp.add_axes([0.10, slider_y(0), 0.34, 0.030]),
                      'v₂.x', PALETTE[1], -5, 5, -1)
sl_sp_y = make_slider(fig_sp.add_axes([0.57, slider_y(0), 0.33, 0.030]),
                      'v₂.y', PALETTE[2], -5, 5,  2)

_, [t_rank, t_span] = text_overlay(
    fig_sp,
    [('rank = 2   (independent)', TEXT),
     ('span = all of ℝ²',           TEXT_DIM)],
    1, view_limit=_VIEW_SP, tick_limit=_LIMIT_SP,
)

def draw_span(val=None):
    ax_sp.clear()
    style_ax(ax_sp, xlim=(-_VIEW_SP, _VIEW_SP), ylim=(-_VIEW_SP, _VIEW_SP), tick_limit=_LIMIT_SP)

    v2 = np.array([sl_sp_x.val, sl_sp_y.val])

    # Stack v1, v2 as columns; rank tells us the dimension of their span
    mat  = np.column_stack([_V1_SP, v2])
    rank = int(np.linalg.matrix_rank(mat))   # 1 = line, 2 = plane

    # Draw span grid: lines parallel to v1 spaced by v2, and vice versa
    # t_rng gives the parametric extent needed to cross the full view
    t_rng = np.array([-25.0, 25.0])
    for k in range(-6, 7):
        # Lines along v1 direction, offset by k*v2
        base = k * v2
        pts  = base[:, None] + _V1_SP[:, None] * t_rng
        ax_sp.plot(pts[0], pts[1], color=PALETTE[0], lw=0.6, alpha=0.35, zorder=1)
        # Lines along v2 direction, offset by k*v1
        base2 = k * _V1_SP
        pts2  = base2[:, None] + v2[:, None] * t_rng
        ax_sp.plot(pts2[0], pts2[1], color=PALETTE[1], lw=0.6, alpha=0.35, zorder=1)

    # v1 (fixed, solid gold)
    ax_sp.annotate('', xy=(_V1_SP[0], _V1_SP[1]), xytext=(0, 0),
        arrowprops={'arrowstyle': '-|>', 'color': PALETTE[0], 'lw': 2.5, 'mutation_scale': 18},
        annotation_clip=False)
    seg_label(ax_sp, 0, 0, _V1_SP[0], _V1_SP[1], 'v₁', PALETTE[0], side=1)

    # v2 (user-controlled, solid seafoam) - only if non-zero
    v2_mag = float(np.hypot(v2[0], v2[1]))
    if v2_mag > 0.05:
        ax_sp.annotate('', xy=(float(v2[0]), float(v2[1])), xytext=(0, 0),
            arrowprops={'arrowstyle': '-|>', 'color': PALETTE[1], 'lw': 2.5, 'mutation_scale': 18},
            annotation_clip=False)
        seg_label(ax_sp, 0, 0, float(v2[0]), float(v2[1]), 'v₂', PALETTE[1], side=-1)

    ax_sp.scatter([0], [0], color=TEXT_DIM, s=20, zorder=5)
    ax_sp.set_xlim(-_VIEW_SP, _VIEW_SP)
    ax_sp.set_ylim(-_VIEW_SP, _VIEW_SP)

    if rank == 2:
        t_rank.set_text('rank = 2   (independent)')
        t_span.set_text('span = all of ℝ²')
    else:
        t_rank.set_text('rank = 1   (dependent)')
        t_span.set_text('span = a line through origin')

    ax_sp.set_title('Span - what can {v₁, v₂} reach?', **TITLE_KW)
    fig_sp.canvas.draw_idle()

sl_sp_x.on_changed(draw_span)
sl_sp_y.on_changed(draw_span)
draw_span()
plt.show()
```

<details>
<summary><b>💻 Under the hood: parametric lines and np.linalg.matrix_rank</b></summary>
<div style="padding:4px 0 4px 16px;"><p style="font-weight:600;font-size:14px;color:#b8860b;margin:16px 0 4px 0;">Drawing the span grid</p><p style="margin:4px 0 10px 0;line-height:1.7;">Each line in the grid is parametric: <code style="font-family:monospace;font-size:0.9em;">base + t * direction</code> as <code style="font-family:monospace;font-size:0.9em;">t</code> sweeps from −25 to +25. Fixing <code style="font-family:monospace;font-size:0.9em;">k</code> and varying <code style="font-family:monospace;font-size:0.9em;">t</code> traces the line <code style="font-family:monospace;font-size:0.9em;">k*v2 + t*v1</code> - parallel to <code style="font-family:monospace;font-size:0.9em;">v1</code>, offset by <code style="font-family:monospace;font-size:0.9em;">k</code> steps along <code style="font-family:monospace;font-size:0.9em;">v2</code>. <code style="font-family:monospace;font-size:0.9em;">np.linspace</code> (or the two-point array here) gives the endpoints; matplotlib clips to the view:</p><pre style="background:#1a2228;color:#c8d8e0;padding:12px 16px;border-left:3px solid #c8a800;border-radius:0 6px 6px 0;font-size:12px;line-height:1.6;overflow-x:auto;font-family:monospace;">t_rng = np.array([-25.0, 25.0])   # parametric range

for k in range(-6, 7):
    base = k &#42; v2                  # offset along v2
    pts  = base[:, None] + v1[:, None] &#42; t_rng
    #       ^^ base becomes a (2,1) column; v1&#42;t_rng is (2,2)
    #          result is (2,2): two endpoints in 2D
    ax.plot(pts[0], pts[1], ...)   # pts[0]=x coords, pts[1]=y coords</pre><p style="font-weight:600;font-size:14px;color:#b8860b;margin:16px 0 4px 0;">np.linalg.matrix_rank - testing independence</p><p style="margin:4px 0 10px 0;line-height:1.7;"><code style="font-family:monospace;font-size:0.9em;">np.linalg.matrix_rank(A)</code> returns the number of linearly independent columns (or rows) in matrix <code style="font-family:monospace;font-size:0.9em;">A</code>. Here the matrix has v1 and v2 as its columns. Rank 2 means they point in independent directions - together they span a 2D space. Rank 1 means one is a scalar multiple of the other - they only span a line:</p><pre style="background:#1a2228;color:#c8d8e0;padding:12px 16px;border-left:3px solid #c8a800;border-radius:0 6px 6px 0;font-size:12px;line-height:1.6;overflow-x:auto;font-family:monospace;">mat  = np.column_stack([v1, v2])   # 2x2 matrix, vectors as columns
rank = np.linalg.matrix_rank(mat)

&#35; v1=(3,1), v2=(-1,2):  rank = 2  (independent, span = plane)
&#35; v1=(3,1), v2=(6,2):   rank = 1  (v2 = 2&#42;v1, span = line)
&#35; v1=(3,1), v2=(0,0):   rank = 1  (zero vector adds nothing)</pre></div>
</details>

+++

---

## 4. Linear independence - does the second vector add anything new?

You just saw the span collapse when $\mathbf{v_2}$ was a scalar multiple of $\mathbf{v_1}$. That collapse has a name: **linear dependence**.

Two vectors are **linearly independent** if neither is a scalar multiple of the other. Equivalently: you cannot write one as a scaled version of the other. They point in genuinely different directions.

Two vectors are **linearly dependent** if one is a scalar multiple of the other; they are parallel (pointing the same or opposite way). In that case, $\mathbf{v_2}$ adds no new reach: the span of $\{\mathbf{v_1}, \mathbf{v_2}\}$ is the same as the span of $\{\mathbf{v_1}\}$ alone, which is just a line.

The key question is: **does the second vector add a new direction?**

| $\mathbf{v_1}$ | $\mathbf{v_2}$ | Independent? | Span |
|---|---|---|---|
| (3, 1) | (−1, 2) | ✅ Yes | All of $\mathbb{R}^2$ |
| (3, 1) | (6, 2) | ❌ No: $\mathbf{v_2} = 2\,\mathbf{v_1}$ | A line |
| (1, 0) | (0, 1) | ✅ Yes | All of $\mathbb{R}^2$ |
| (2, 3) | (−4, −6) | ❌ No: $\mathbf{v_2} = −2\,\mathbf{v_1}$ | A line |

### The rank test in code

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
# np.linalg.matrix_rank counts independent directions
pairs = [
    (Vector(3, 1),  Vector(-1, 2),  "independent"),
    (Vector(3, 1),  Vector(6,  2),  "v2 = 2*v1  - dependent"),
    (Vector(1, 0),  Vector(0,  1),  "standard basis - independent"),
    (Vector(2, 3),  Vector(-4,-6),  "v2 = -2*v1 - dependent"),
]

for v1, v2, label in pairs:
    mat  = np.column_stack([v1.components, v2.components])
    rank = np.linalg.matrix_rank(mat)
    span = "plane (ℝ²)" if rank == 2 else "line"
    print(f"v1={v1}  v2={v2}  →  rank={rank}  span={span}  ({label})")
```

---

## 5. Basis vectors - the minimal spanning set

A forest navigation system doesn't need to record every possible path. It records two directions (say, north and east) - and describes any location as "x km east, y km north." Two directions, every point reachable. No redundancy.

That is a **basis**.

A basis for a vector space is a set of vectors that:
1. **Spans** the space: you can reach every point as a linear combination
2. **Is linearly independent:** no vector in the set is redundant

For 2D space, any two independent vectors form a basis.

### The standard basis - one choice among many

The most common choice is the **standard basis**:

$$\hat{\imath} = (1, 0) \qquad \hat{\jmath} = (0, 1)$$

> **Notation:** The hat symbols $\hat{\imath}$ (i-hat) and $\hat{\jmath}$ (j-hat) are the standard names for the two standard basis vectors. They are unit vectors (length 1) pointing along the positive x-axis and positive y-axis respectively.

Every 2D vector is a linear combination of $\hat{\imath}$ and $\hat{\jmath}$:

$$(3, 4) = 3\,\hat{\imath} + 4\,\hat{\jmath} = 3\,(1, 0) + 4\,(0, 1)$$

Here is the key insight: **the coordinates $(3, 4)$ are the coefficients** of $\hat{\imath}$ and $\hat{\jmath}$ in the linear combination. The number $3$ is "how much $\hat{\imath}$" and $4$ is "how much $\hat{\jmath}$." Coordinates *are* coefficients.

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
i_hat = Vector(1, 0)   # î - points along the x-axis
j_hat = Vector(0, 1)   # ĵ - points along the y-axis
v     = Vector(3, 4)

# Decompose v into the standard basis
print(f"î = {i_hat}")
print(f"ĵ = {j_hat}")
print(f"v = {v}")
print()
print(f"v = {v.x:g}·î  +  {v.y:g}·ĵ")
print(f"  = {v.x:g}·{i_hat} + {v.y:g}·{j_hat}")
print(f"  = {i_hat * v.x} + {j_hat * v.y}")
print(f"  = {i_hat * v.x + j_hat * v.y}")
print()
# The standard basis forms the identity matrix:
# stacking î and ĵ as rows gives the 2×2 identity
basis_matrix = np.vstack([i_hat.components, j_hat.components])
print(f"Standard basis matrix (î and ĵ as rows):\n{basis_matrix}")
```

### Play with it - see the coordinates as coefficients

The vector (x, y) is *defined* by the linear combination $x\,\hat{\imath} + y\,\hat{\jmath}$. The dashed lines in Lesson 1 were always showing you this decomposition - you just didn't know to call them "basis coefficients" yet.

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
_LIMIT_BS = 5
_VIEW_BS  = _LIMIT_BS * 1.05

fig_bs = plt.figure(figsize=GRAPH_FIGSIZE, facecolor=BACKGROUND)
configure_canvas(fig_bs)
ax_bs = fig_bs.add_axes(slider_rect(1))

sl_bs_x = make_slider(fig_bs.add_axes([0.10, slider_y(0), 0.34, 0.030]), 'x', PALETTE[1], -5, 5, 3)
sl_bs_y = make_slider(fig_bs.add_axes([0.56, slider_y(0), 0.34, 0.030]), 'y', PALETTE[2], -5, 5, 2)

_, [t_x, t_y, t_v] = text_overlay(
    fig_bs,
    [('x·î = (3, 0)',    PALETTE[1]),
     ('y·ĵ = (0, 2)',    PALETTE[2]),
     ('v  = x·î + y·ĵ = (3, 2)', TEXT)],
    1, view_limit=_VIEW_BS, tick_limit=_LIMIT_BS,
)

def draw_basis(val=None):
    ax_bs.clear()
    style_ax(ax_bs, xlim=(-_VIEW_BS, _VIEW_BS), ylim=(-_VIEW_BS, _VIEW_BS), tick_limit=_LIMIT_BS)

    x, y = sl_bs_x.val, sl_bs_y.val

    # Show î and ĵ as faint unit arrows
    ax_bs.annotate('', xy=(1, 0), xytext=(0, 0),
        arrowprops={'arrowstyle': '-|>', 'color': PALETTE[1], 'lw': 1.2, 'mutation_scale': 12,
                    'alpha': 0.4},
        annotation_clip=False)
    ax_bs.annotate('', xy=(0, 1), xytext=(0, 0),
        arrowprops={'arrowstyle': '-|>', 'color': PALETTE[2], 'lw': 1.2, 'mutation_scale': 12,
                    'alpha': 0.4},
        annotation_clip=False)
    ax_bs.text(1.12, 0.12, 'î', color=PALETTE[1], fontsize=10,
        fontfamily='monospace', alpha=0.45)
    ax_bs.text(0.12, 1.12, 'ĵ', color=PALETTE[2], fontsize=10,
        fontfamily='monospace', alpha=0.45)

    # x·î component arrow (seafoam)
    if abs(x) > 0.01:
        ax_bs.annotate('', xy=(x, 0), xytext=(0, 0),
            arrowprops={'arrowstyle': '-|>', 'color': PALETTE[1], 'lw': 2.5, 'mutation_scale': 16},
            annotation_clip=False)

    # y·ĵ component arrow placed at tip of x·î (terracotta)
    if abs(y) > 0.01:
        ax_bs.annotate('', xy=(x, y), xytext=(x, 0),
            arrowprops={'arrowstyle': '-|>', 'color': PALETTE[2], 'lw': 1.5, 'mutation_scale': 16,
                        'linestyle': 'dashed'},
            annotation_clip=False)

    # v = x·î + y·ĵ (the result - solid gold)
    if abs(x) > 0.01 or abs(y) > 0.01:
        ax_bs.annotate('', xy=(x, y), xytext=(0, 0),
            arrowprops={'arrowstyle': '-|>', 'color': PALETTE[0], 'lw': 2.5, 'mutation_scale': 18},
            annotation_clip=False)
        seg_label(ax_bs, 0, 0, x, y, 'v', PALETTE[0], side=1)

    ax_bs.scatter([0], [0], color=TEXT_DIM, s=20, zorder=5)

    t_x.set_text(f'x·î = ({x:g}, 0)')
    t_y.set_text(f'y·ĵ = (0, {y:g})')
    t_v.set_text(f'v  = x·î + y·ĵ = ({x:g}, {y:g})')

    ax_bs.set_title(f'v = {x:g}·î + {y:g}·ĵ  -  coordinates as basis coefficients', **TITLE_KW)
    ax_bs.set_xlim(-_VIEW_BS, _VIEW_BS)
    ax_bs.set_ylim(-_VIEW_BS, _VIEW_BS)
    fig_bs.canvas.draw_idle()

sl_bs_x.on_changed(draw_basis)
sl_bs_y.on_changed(draw_basis)
draw_basis()
plt.show()
```

---

## 6. The coordinate grid is constructed, not given

Here is something that is easy to miss: the x-y grid you've been drawing on does not exist in the geometry of space. There is no reason, in nature, that the right angle at the bottom-left of a graph paper sheet should be the reference frame. You put it there.

The standard basis $\hat{\imath}, \hat{\jmath}$ is *one choice among infinitely many*. A different choice of two independent vectors gives a different grid - and the same point in the plane will have different coordinates in the new grid.

The diagram below shows the same vector expressed in two bases. The vector doesn't move; only the coordinate description changes.

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
# The same vector v = (3, 2) expressed in two different bases.
# Standard basis: î=(1,0), ĵ=(0,1)  →  v = 3î + 2ĵ
# Custom basis:   e1=(2,1), e2=(-1,1) →  v = c1·e1 + c2·e2  (solve for c1, c2)

v = np.array([3.0, 2.0])
e1 = np.array([2.0, 1.0])
e2 = np.array([-1.0, 1.0])

# To find (c1, c2): solve the system  [e1 | e2] * [c1; c2] = v
B  = np.column_stack([e1, e2])   # 2x2 matrix with e1, e2 as columns
cs = np.linalg.solve(B, v)       # np.linalg.solve: finds x such that B @ x = v
c1, c2 = cs[0], cs[1]

print("v in standard basis: (3, 2)  → 3·î + 2·ĵ")
print(f"v in custom basis:   (c1, c2) = ({c1:.4f}, {c2:.4f})")
print(f"Verify: {c1:.4f}·e1 + {c2:.4f}·e2 = {c1*e1 + c2*e2}  ✓")
print()
print("The vector is the same arrow. Only the description changes.")

# ── Static diagram ────────────────────────────────────────────────────────────
fig_cb, ax_cb = make_axes(xlim=(-1.5, 4.5), ylim=(-0.5, 4.0), tick_limit=4)

# Draw standard grid lines (faint)
for k in range(-1, 5):
    ax_cb.axhline(k, color=TEXT_DIM, lw=0.4, alpha=0.25)
    ax_cb.axvline(k, color=TEXT_DIM, lw=0.4, alpha=0.25)

# Draw custom grid lines (faint teal/terracotta)
t_rng = np.array([-5.0, 5.0])
for k in np.arange(-2, 4):
    base  = k * e2
    pts   = base[:, None] + e1[:, None] * t_rng
    ax_cb.plot(pts[0], pts[1], color=PALETTE[1], lw=0.5, alpha=0.35)
    base2 = k * e1
    pts2  = base2[:, None] + e2[:, None] * t_rng
    ax_cb.plot(pts2[0], pts2[1], color=PALETTE[2], lw=0.5, alpha=0.35)

# Standard basis arrows (faint)
ax_cb.annotate('', xy=(1, 0), xytext=(0, 0),
    arrowprops={'arrowstyle': '-|>', 'color': PALETTE[1], 'lw': 1.2, 'mutation_scale': 12, 'alpha': 0.45},
    annotation_clip=False)
ax_cb.annotate('', xy=(0, 1), xytext=(0, 0),
    arrowprops={'arrowstyle': '-|>', 'color': PALETTE[2], 'lw': 1.2, 'mutation_scale': 12, 'alpha': 0.45},
    annotation_clip=False)
ax_cb.text(1.08, 0.12, 'î', color=PALETTE[1], fontsize=9, fontfamily='monospace', alpha=0.5)
ax_cb.text(0.1, 1.12, 'ĵ', color=PALETTE[2], fontsize=9, fontfamily='monospace', alpha=0.5)

# Custom basis arrows (solid)
ax_cb.annotate('', xy=(e1[0], e1[1]), xytext=(0, 0),
    arrowprops={'arrowstyle': '-|>', 'color': PALETTE[1], 'lw': 2.0, 'mutation_scale': 16},
    annotation_clip=False)
ax_cb.annotate('', xy=(e2[0], e2[1]), xytext=(0, 0),
    arrowprops={'arrowstyle': '-|>', 'color': PALETTE[2], 'lw': 2.0, 'mutation_scale': 16},
    annotation_clip=False)
ax_cb.text(e1[0] * 1.12, e1[1] + 0.12, 'e₁', color=PALETTE[1], fontsize=10,
    fontfamily='monospace')
ax_cb.text(e2[0] - 0.3, e2[1] * 1.15, 'e₂', color=PALETTE[2], fontsize=10,
    fontfamily='monospace')

# v itself (gold)
ax_cb.annotate('', xy=(v[0], v[1]), xytext=(0, 0),
    arrowprops={'arrowstyle': '-|>', 'color': PALETTE[0], 'lw': 2.5, 'mutation_scale': 18},
    annotation_clip=False)
ax_cb.text(v[0] + 0.1, v[1] + 0.12, 'v = (3, 2)', color=PALETTE[0], fontsize=10,
    fontfamily='monospace')

ax_cb.scatter([0], [0], color=TEXT_DIM, s=25, zorder=5)
ax_cb.set_title('Same vector, two bases - same arrow, different coordinates', **TITLE_KW)
plt.show()
```

<details>
<summary><b>💻 Under the hood - <code style="font-family:monospace;font-size:0.9em;">np.linalg.solve</code> and change of basis</b></summary>
<div style="padding:4px 0 4px 16px;"><p style="font-weight:600;font-size:14px;color:#b8860b;margin:16px 0 4px 0;">Finding coordinates in a custom basis</p><p style="margin:4px 0 10px 0;line-height:1.7;">Expressing a vector in a new basis means finding the scalars <code style="font-family:monospace;font-size:0.9em;">c1, c2</code> such that <code style="font-family:monospace;font-size:0.9em;">c1*e1 + c2*e2 = v</code>. This is a system of linear equations. In matrix form: <code style="font-family:monospace;font-size:0.9em;">B @ [c1, c2] = v</code> where <code style="font-family:monospace;font-size:0.9em;">B</code> has <code style="font-family:monospace;font-size:0.9em;">e1</code> and <code style="font-family:monospace;font-size:0.9em;">e2</code> as its columns. <code style="font-family:monospace;font-size:0.9em;">np.linalg.solve(B, v)</code> finds the unique solution:</p><pre style="background:#1a2228;color:#c8d8e0;padding:12px 16px;border-left:3px solid #c8a800;border-radius:0 6px 6px 0;font-size:12px;line-height:1.6;overflow-x:auto;font-family:monospace;">B  = np.column_stack([e1, e2])   # stack vectors as columns
&#35; np.column_stack: takes a sequence of 1D arrays and stacks them
&#35;                  as columns of a 2D matrix

cs = np.linalg.solve(B, v)
&#35; np.linalg.solve(A, b): finds x such that A @ x = b
&#35; Uses Gaussian elimination; requires A to be square and invertible
&#35; (i.e. e1 and e2 must be linearly independent)</pre><p style="font-weight:600;font-size:14px;color:#b8860b;margin:16px 0 4px 0;">Why this works</p><p style="margin:4px 0 10px 0;line-height:1.7;">The columns of <code style="font-family:monospace;font-size:0.9em;">B</code> are the basis vectors. The equation <code style="font-family:monospace;font-size:0.9em;">B @ cs = v</code> says "scale column 1 by cs[0], scale column 2 by cs[1], sum them - result is v." That is exactly a linear combination. Solving it backwards gives the coordinates.</p></div>
</details>

+++

---

## Where this shows up in the real world

### RGB colour - a basis for colour space

Every colour on your screen is a linear combination of three basis vectors: pure red (1, 0, 0), pure green (0, 1, 0), and pure blue (0, 0, 1). A coral colour might be (0.96, 0.32, 0.24) - 96% red, 32% green, 24% blue.

The three primaries are independent (none is a combination of the other two) and together they span the whole colour gamut. They form a basis for colour space. The RGB coordinates of a colour *are* the coefficients in this basis.

### Word embeddings - meaning has geometry

A language model represents each word as a vector in a high-dimensional space (perhaps 768 dimensions). "King" and "queen" have vectors that are close together (similar meaning), both far from "potato."

The "directions" in that 768D space encode semantic meaning. One direction might correspond to royalty, another to gender, another to plurality. The model learned its basis by reading billions of words and finding which directions best separate meaning.

You can't visualise 768 dimensions. But the ideas are identical to what you just learned: linear combinations, span, and basis vectors. The math doesn't change - only the dimension does.

### The coordinate grid itself

The xy-grid you learned in school is not a law of nature. It is a basis, specifically the standard basis $\hat{\imath}, \hat{\jmath}$. A 3D animator works in a space where the three basis vectors are called **right**, **up**, and **forward** - chosen to match the camera's orientation, not any abstract notion of "the x-axis."

The next time you see an x-y axis, remember: someone chose those directions. Other choices are possible, and some are more useful. That is what Lesson 3 is about.

+++

---

## What you've learned

| Concept | In plain terms | The math | The code |
| --- | --- | --- | --- |
| **Vector addition** | place b's tail at a's tip | $(a_x + b_x,\ a_y + b_y)$ | `a + b` (`Vector.__add__`) |
| **Linear combination** | scale each, then add | $c_1\mathbf{v_1} + c_2\mathbf{v_2}$ | `v1 * c1 + v2 * c2` |
| **Span** | all reachable points | $\{c_1\mathbf{v_1} + c_2\mathbf{v_2} : c_1, c_2 \in \mathbb{R}\}$ | parametric lines |
| **Linear independence** | no vector is redundant | $\mathbf{v_2} \ne k\,\mathbf{v_1}$ for any $k$ | `np.linalg.matrix_rank` |
| **Basis** | minimal spanning set | $n$ independent vectors in $n$-D space | `np.column_stack`, `np.linalg.solve` |
| **Standard basis** | the familiar xy grid | $\hat{\imath} = (1, 0),\ \hat{\jmath} = (0, 1)$ | `Vector(1, 0)`, `Vector(0, 1)` |

---

## What's next - Lesson 3: Linear Transformations and Matrices

You now know what a basis *is*: a set of vectors that build the coordinate system. Lesson 3 asks what happens when you *transform* that system.

**Linear transformations** move every vector in a consistent, structure-preserving way. They can rotate, scale, shear, or project - but they always keep lines straight and the origin fixed.

**Matrices** are how we record a transformation. The key insight: to describe where *any* input vector goes, you only need to record where the basis vectors land. Once you know where $\hat{\imath}$ and $\hat{\jmath}$ end up, the transformation of every other vector follows automatically from the linear combination structure you learned today.

That is why Lesson 2 had to come before Lesson 3. The basis is the stage. Lesson 3 makes it move.
