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

# Lesson 1: Vectors
### Direction and magnitude - the grammar of movement

---

## First: what's a scalar?

A **scalar** is just a plain number.

Temperature: 72°F. Distance: 5 miles. A price: $42. Your age. The volume on your speakers. One number, one piece of information. No direction involved - just a magnitude.

That's a scalar. You've been working with them your whole life.

---

## Then what's a vector?

Nature is rarely satisfied with just a number.

A raindrop doesn't just fall at *some speed*; it falls at 9 m/s **downward**. Wind doesn't just blow at *some strength*; it blows at 15 knots **northwest**. A river doesn't just flow at *some rate* - it carves a path with both speed and direction. Even a growing tree branch encodes direction: not just how long it is, but which way it reaches toward light.

That combination, **magnitude** (the scalar part: how much) + **direction** (which way), is what a **vector** is.

You already encounter vectors constantly, even if you haven't called them that. In code: a velocity is a speed *and* a direction. In painting: a brushstroke has force and angle. In photography: light falls from a specific direction, and that direction changes everything. In game development: every object that moves has a vector. Vectors are the grammar of anything that *goes somewhere*.

In 2D, a vector is two numbers: **x** (horizontal) and **y** (vertical). That's it. Simple ingredients, but almost everything in linear algebra is built from them.

---

## Setup

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
%matplotlib widget

import sys; print(sys.version)
sys.path.insert(0, '..')

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.widgets as mwidgets
from linalg import Vector
from linalg.style import make_axes, style_ax, configure_canvas, label_near_tip, seg_label, text_overlay, make_slider, PALETTE, TEXT, TEXT_DIM, BACKGROUND, AXIS, GRID, GRAPH_FIGSIZE, GRAPH_RECT, TITLE_KW, slider_rect, slider_y
```

---

## 1. Your first vector

`Vector(3, 4)` means: go right 3, go up 4. That's a direction and a reach.

The dashed lines in the plot are the **components**: the x-component (horizontal reach) and y-component (vertical reach). They show how much of the vector goes in each direction. The solid arrow is the vector itself: the diagonal that results from combining both components.

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
v = Vector(3, 4)
v.show()
```

<details>
<summary><b>💻 Under the hood: how <code style="font-family:monospace;font-size:0.9em;">Vector(3, 4)</code> becomes a plot</b></summary>
<div style="padding:4px 0 4px 16px;"><p style="font-weight:600;font-size:14px;color:#b8860b;margin:16px 0 4px 0;">Step 1 - Vector(3, 4) calls __init__</p><p style="margin:4px 0 10px 0;line-height:1.7;">When you write <code style="font-family:monospace;font-size:0.9em;">Vector(3, 4)</code>, Python passes 3 and 4 as <code style="font-family:monospace;font-size:0.9em;">*components</code> - a variadic argument that collects any number of values into a tuple. <code style="font-family:monospace;font-size:0.9em;">__init__</code> stores them as a single NumPy array. That's the only attribute it creates:</p><pre style="background:#1a2228;color:#c8d8e0;padding:12px 16px;border-left:3px solid #c8a800;border-radius:0 6px 6px 0;font-size:12px;line-height:1.6;overflow-x:auto;font-family:monospace;">class Vector:
    def __init__(self, &#42;components: float) -&gt; None:
        # &#42;components collects ALL arguments into a tuple: (3, 4)
        self._data = np.array(components, dtype=np.float64)
        # v.__dict__ == {'_data': array([3., 4.])}  - nothing else is stored</pre><p style="font-weight:600;font-size:14px;color:#b8860b;margin:16px 0 4px 0;">Step 2 - v.x and v.y are properties, not stored values</p><p style="margin:4px 0 10px 0;line-height:1.7;"><code style="font-family:monospace;font-size:0.9em;">@property</code> is a Python decorator that lets you call a method as if it were an attribute - <code style="font-family:monospace;font-size:0.9em;">v.x</code> instead of <code style="font-family:monospace;font-size:0.9em;">v.x()</code>. The value is computed on access, not stored by <code style="font-family:monospace;font-size:0.9em;">__init__</code>:</p><pre style="background:#1a2228;color:#c8d8e0;padding:12px 16px;border-left:3px solid #c8a800;border-radius:0 6px 6px 0;font-size:12px;line-height:1.6;overflow-x:auto;font-family:monospace;">@property
def x(self) -&gt; float:
    return float(self._data[0])   # reads from _data on demand

@property
def y(self) -&gt; float:
    return float(self._data[1])   # reads from _data on demand</pre><p style="margin:4px 0 10px 0;line-height:1.7;">So <code style="font-family:monospace;font-size:0.9em;">v.x</code> returns <code style="font-family:monospace;font-size:0.9em;">v._data[0]</code> and <code style="font-family:monospace;font-size:0.9em;">v.y</code> returns <code style="font-family:monospace;font-size:0.9em;">v._data[1]</code>. This is why <code style="font-family:monospace;font-size:0.9em;">Vector</code> works for any number of dimensions - <code style="font-family:monospace;font-size:0.9em;">x</code> and <code style="font-family:monospace;font-size:0.9em;">y</code> are just named shortcuts into <code style="font-family:monospace;font-size:0.9em;">_data</code>.</p><p style="font-weight:600;font-size:14px;color:#b8860b;margin:16px 0 4px 0;">Step 3 - v.show() calls the show method</p><p style="margin:4px 0 10px 0;line-height:1.7;"><code style="font-family:monospace;font-size:0.9em;">v.show()</code> is Python shorthand for <code style="font-family:monospace;font-size:0.9em;">Vector.show(v)</code> - <code style="font-family:monospace;font-size:0.9em;">v</code> passes in as <code style="font-family:monospace;font-size:0.9em;">self</code>. Here's the core of what <code style="font-family:monospace;font-size:0.9em;">show()</code> does:</p><pre style="background:#1a2228;color:#c8d8e0;padding:12px 16px;border-left:3px solid #c8a800;border-radius:0 6px 6px 0;font-size:12px;line-height:1.6;overflow-x:auto;font-family:monospace;">tail = (0.0, 0.0)   # where the arrow starts - the origin
head = (v.x, v.y)   # computed from v._data[0] and v._data[1]

fig, ax = make_axes(...)  # create the styled canvas

&#35; ax.annotate() draws an arrow. '' = no text label, just the arrow.
&#35; xy = tip (head),  xytext = tail
ax.annotate("", xy=head, xytext=tail,
    arrowprops=dict(
        arrowstyle="-|&gt;",    # line ending in a filled triangular head
        lw=2.5,              # line width in points
        mutation_scale=18,   # controls arrowhead size
    )
)

&#35; ax.plot() draws a line. [x_start, x_end], [y_start, y_end]
ax.plot([0, head[0]], [0, 0],          linestyle='--')  # x-component
ax.plot([head[0], head[0]], [0, head[1]], linestyle='--')  # y-component

plt.show()  # render and display</pre></div>
</details>

+++

---

## Play with it - drag the sliders

Things to notice as you explore:
- **x = 0** → the vector points straight up. No horizontal intent at all.
- **x = y > 0** → exactly 45°, the diagonal. Both components equal and positive.
- **both negative** → the vector flips into the third quadrant (down-left).
- **large magnitude** → the arrow grows. The *shape* of the component triangle scales uniformly.

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
_SLIDER_LIMIT = 6
_INIT_X = 3
_INIT_Y = 4

fig_v = plt.figure(figsize=GRAPH_FIGSIZE, facecolor=BACKGROUND)
configure_canvas(fig_v)
main_ax_v = fig_v.add_axes(slider_rect(1))

sl_vx = make_slider(fig_v.add_axes([0.10, slider_y(0), 0.34, 0.030]), 'x', PALETTE[1], -6, 6, _INIT_X)
sl_vy = make_slider(fig_v.add_axes([0.56, slider_y(0), 0.34, 0.030]), 'y', PALETTE[2], -6, 6, _INIT_Y)

# Overlay created once - updated each draw via set_text()
_, [val_vec, val_mag, val_ang] = text_overlay(
    fig_v,
    [("v = (-6, -6)", TEXT), ("|v| = 8.485", TEXT), ("θ  = undefined", PALETTE[3])],
    1,
    view_limit=_SLIDER_LIMIT * 1.05, tick_limit=_SLIDER_LIMIT,
)

def draw_vector(val=None):
    view = _SLIDER_LIMIT * 1.05
    main_ax_v.clear()
    style_ax(main_ax_v, xlim=(-view, view), ylim=(-view, view), tick_limit=_SLIDER_LIMIT)

    x, y = int(sl_vx.val), int(sl_vy.val)
    v = Vector(x, y)

    if v.magnitude() > 0.01:
        ann = main_ax_v.annotate('', xy=(x, y), xytext=(0.0, 0.0),
            arrowprops=dict(arrowstyle='-|>', color=PALETTE[0], lw=2.2, mutation_scale=18),
            annotation_clip=False)
        ann.set_clip_on(True)
        main_ax_v.plot([0, x], [0, 0], color=PALETTE[1], lw=1.2, ls='--', alpha=0.65, zorder=2)
        main_ax_v.plot([x, x], [0, y], color=PALETTE[2], lw=1.2, ls='--', alpha=0.65, zorder=2)
        main_ax_v.scatter([x], [y], color=PALETTE[0], s=40, zorder=8)
        seg_label(main_ax_v, 0, 0, x, y, 'v', PALETTE[0])

        theta_deg = v.angle()
        if abs(theta_deg) > 1:
            arc_r = view * 0.15
            main_ax_v.add_patch(mpatches.Arc((0, 0), arc_r * 2, arc_r * 2, angle=0,
                theta1=min(0.0, theta_deg), theta2=max(0.0, theta_deg),
                color=PALETTE[3], lw=1.2, alpha=0.6))
            mid = np.radians(theta_deg / 2)
            main_ax_v.text(arc_r * 1.4 * np.cos(mid), arc_r * 1.4 * np.sin(mid),
                f'θ={theta_deg:.1f}°', color=PALETTE[3], fontsize=8, fontfamily='monospace',
                ha='center', va='center')

    main_ax_v.set_title('Vector - components and magnitude', **TITLE_KW)
    val_vec.set_text(f"v = ({x}, {y})")
    val_mag.set_text(f"|v| = {v.magnitude():.3f}")
    val_ang.set_text(f"θ  = {v.angle():.2f}°" if v.magnitude() > 0.01 else "θ  = undefined")
    main_ax_v.set_xlim(-view, view)
    main_ax_v.set_ylim(-view, view)
    fig_v.canvas.draw_idle()

for _sl in [sl_vx, sl_vy]:
    _sl.on_changed(draw_vector)
draw_vector()
plt.show()
```

---

## 2. Magnitude - how far does it reach?

The **magnitude** of a vector is its length. The formula comes from the **Pythagorean theorem**: in a right triangle, the square of the hypotenuse equals the sum of the squares of the other two sides: $a^2 + b^2 = c^2$.

The components form a right triangle. x is the base, y is the height. The vector is the hypotenuse.

$$|v| = \sqrt{x^2 + y^2}$$

> **Notation:** The vertical bars $|v|$ are the standard symbol for *"the magnitude of v"* - just as $|{-5}|$ means the absolute value (distance from zero) of a number, $|v|$ means the length (distance from origin) of a vector. You'll see this throughout linear algebra.

For `Vector(3, 4)`:
$$\sqrt{3^2 + 4^2} = \sqrt{9 + 16} = \sqrt{25} = 5$$

The **3-4-5 triangle** is one of the most famous Pythagorean triples. It appears in ancient Egyptian surveying, cathedral architecture, and every high school geometry class. Nature keeps returning to simple integer ratios.

+++

<details>
<summary><b>💻 Under the hood: how <code style="font-family:monospace;font-size:0.9em;">magnitude()</code> works</b></summary>
<div style="padding:4px 0 4px 16px;"><p style="font-weight:600;font-size:14px;color:#b8860b;margin:16px 0 4px 0;">What magnitude() does</p><p style="margin:4px 0 10px 0;line-height:1.7;">The magnitude is Pythagoras: <code style="font-family:monospace;font-size:0.9em;">sqrt(x² + y²)</code>. NumPy has two ways to compute it - both give the same answer:</p><pre style="background:#1a2228;color:#c8d8e0;padding:12px 16px;border-left:3px solid #c8a800;border-radius:0 6px 6px 0;font-size:12px;line-height:1.6;overflow-x:auto;font-family:monospace;">x, y = 3.0, 4.0

&#35; Option 1 - write Pythagoras explicitly
np.sqrt(x&#42;&#42;2 + y&#42;&#42;2)              # → 5.0

&#35; Option 2 - np.linalg.norm  ("norm" means "length" in math)
np.linalg.norm(np.array([x, y]))  # → 5.0

&#35; magnitude() uses option 2 internally:
&#35;   return float(np.linalg.norm(self._data))</pre><p style="margin:4px 0 10px 0;line-height:1.7;">Magnitude is always non-negative - it's a distance, and distances don't have signs:</p><pre style="background:#1a2228;color:#c8d8e0;padding:12px 16px;border-left:3px solid #c8a800;border-radius:0 6px 6px 0;font-size:12px;line-height:1.6;overflow-x:auto;font-family:monospace;">Vector( 3,  4).magnitude() = 5.0
Vector(-3, -4).magnitude() = 5.0   ← same distance, opposite direction
Vector( 0,  0).magnitude() = 0.0   ← the zero vector</pre></div>
</details>

+++

### Scalar and angle - two independent controls

A vector has two independent controls: **scalar** (how much, including sign) and **angle** (which way).

- Drag **scalar:** the arrow grows and shrinks. Positive: same direction as the angle. Negative: direction reverses.
- Drag **angle:** the arrow rotates. The scalar doesn't change.

The magnitude of the result is always `|scalar|`, the absolute value, always positive. A scalar of +3 and −3 produce arrows of the same length pointing opposite ways.

Watch what happens at zero: the arrow disappears (the zero vector has no direction), then reappears on the other side.

+++

---

### Scaling - a preview

Multiplying a vector by a scalar stretches, shrinks, or reverses it. Every component gets multiplied by the same number:

$$s \times (x,\ y) = (s \cdot x,\ s \cdot y)$$

- **s > 1:** the vector stretches (same direction, longer)
- **0 < s < 1:** the vector shrinks (same direction, shorter)
- **s = 0:** every component becomes zero - the **zero vector**, a point at the origin with no direction
- **s < 0:** the vector **reverses direction** and scales by $|s|$

The magnitude of the result is always the absolute value of the scalar times the original length:

$$|s \times v| = |s| \times |v|$$

This is why magnitude can never be negative. The sign of the scalar controls direction; the length is always positive. Multiplying by $-1$ is how you reverse a vector: same length, opposite direction.

Scaling appears again in Lesson 2, where it becomes the building block of linear combinations; every combination of vectors is just scaled vectors added together. (There is no vector ÷ vector: division requires a unique inverse, and vectors don't have one.)

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
_INIT_S     = 3.0  # scale magnitude
_INIT_THETA = 45   # direction angle

fig_sa = plt.figure(figsize=GRAPH_FIGSIZE, facecolor=BACKGROUND)
configure_canvas(fig_sa)
main_ax_sa = fig_sa.add_axes(slider_rect(1))

sl_sc = make_slider(fig_sa.add_axes([0.10, slider_y(0), 0.34, 0.030]), 's', PALETTE[0], -6, 6, _INIT_S, step=0.5)
sl_an = make_slider(fig_sa.add_axes([0.56, slider_y(0), 0.34, 0.030]), 'θ', PALETTE[3], 0, 360, _INIT_THETA, step=5)

def draw_scalar_angle(val=None):
    view = _SLIDER_LIMIT * 1.05
    main_ax_sa.clear()
    style_ax(main_ax_sa, xlim=(-view, view), ylim=(-view, view), tick_limit=_SLIDER_LIMIT)

    scalar = sl_sc.val
    angle  = int(sl_an.val)
    theta  = np.radians(angle)
    x = scalar * np.cos(theta)
    y = scalar * np.sin(theta)
    mag = abs(scalar)

    if abs(scalar) > 1e-10:
        ann = main_ax_sa.annotate('', xy=(x, y), xytext=(0.0, 0.0),
            arrowprops=dict(arrowstyle='-|>', color=PALETTE[0], lw=2.2, mutation_scale=18),
            annotation_clip=False)
        ann.set_clip_on(True)
        main_ax_sa.plot([0, x], [0, 0], color=PALETTE[1], lw=1.2, ls='--', alpha=0.65, zorder=2)
        main_ax_sa.plot([x, x], [0, y], color=PALETTE[2], lw=1.2, ls='--', alpha=0.65, zorder=2)
        main_ax_sa.scatter([x], [y], color=PALETTE[0], s=40, zorder=8)
        seg_label(main_ax_sa, 0, 0, x, y, 'v', PALETTE[0])

        actual_deg = np.degrees(np.arctan2(y, x))
        if abs(actual_deg) > 1:
            arc_r = view * 0.15
            main_ax_sa.add_patch(mpatches.Arc((0, 0), arc_r * 2, arc_r * 2, angle=0,
                theta1=min(0.0, actual_deg), theta2=max(0.0, actual_deg),
                color=PALETTE[3], lw=1.2, alpha=0.6))
            mid = np.radians(actual_deg / 2)
            main_ax_sa.text(arc_r * 1.3 * np.cos(mid), arc_r * 1.3 * np.sin(mid),
                f'{actual_deg:.1f}°', color=PALETTE[3], fontsize=8, fontfamily='monospace',
                ha='center', va='center')
    else:
        main_ax_sa.scatter([0], [0], color=PALETTE[0], s=40, zorder=8)

    main_ax_sa.set_title(
        f'Scale and direction   s = {scalar:g},  θ = {angle}°,  |v| = {mag:g}',
        **TITLE_KW,
    )
    fig_sa.canvas.draw_idle()

for _sl in [sl_sc, sl_an]:
    _sl.on_changed(draw_scalar_angle)
draw_scalar_angle()
plt.show()
```

<details>
<summary><b>💻 Under the hood: how the scale and direction widget works</b></summary>
<div style="padding:4px 0 4px 16px;"><p style="font-weight:600;font-size:14px;color:#b8860b;margin:16px 0 4px 0;">SOH-CAH-TOA in reverse</p><p style="margin:4px 0 10px 0;line-height:1.7;">The direction section showed that for a vector with magnitude |v| and angle θ: <code style="font-family:monospace;font-size:0.9em;">cos θ = x / |v|</code> and <code style="font-family:monospace;font-size:0.9em;">sin θ = y / |v|</code>. Rearranging both sides gives the components directly from the angle:</p><pre style="background:#1a2228;color:#c8d8e0;padding:12px 16px;border-left:3px solid #c8a800;border-radius:0 6px 6px 0;font-size:12px;line-height:1.6;overflow-x:auto;font-family:monospace;">x = |v| &#42; cos θ  →  x = scalar &#42; cos(theta)
y = |v| &#42; sin θ  →  y = scalar &#42; sin(theta)</pre><p style="margin:4px 0 10px 0;line-height:1.7;">That's exactly what the draw function computes:</p><pre style="background:#1a2228;color:#c8d8e0;padding:12px 16px;border-left:3px solid #c8a800;border-radius:0 6px 6px 0;font-size:12px;line-height:1.6;overflow-x:auto;font-family:monospace;">theta = np.radians(angle)   # np.radians() converts degrees → radians
                            # Python's trig functions use radians, not degrees
x = scalar &#42; np.cos(theta)  # np.cos() - the cosine of theta
y = scalar &#42; np.sin(theta)  # np.sin() - the sine of theta</pre><p style="font-weight:600;font-size:14px;color:#b8860b;margin:16px 0 4px 0;">Displaying the angle back in degrees</p><p style="margin:4px 0 10px 0;line-height:1.7;">To show the angle in the title, the draw function uses <code style="font-family:monospace;font-size:0.9em;">np.arctan2</code> rather than the slider value directly. This handles negative scalars correctly - if <code style="font-family:monospace;font-size:0.9em;">scalar</code> is negative, the vector points opposite to the slider angle, and <code style="font-family:monospace;font-size:0.9em;">arctan2</code> gives the true direction:</p><pre style="background:#1a2228;color:#c8d8e0;padding:12px 16px;border-left:3px solid #c8a800;border-radius:0 6px 6px 0;font-size:12px;line-height:1.6;overflow-x:auto;font-family:monospace;">actual_deg = np.degrees(np.arctan2(y, x))
&#35;            np.degrees() converts radians → degrees (inverse of np.radians)</pre></div>
</details>

+++

---

## 3. Direction - the angle

Every vector points *somewhere*. We measure that direction as the angle it makes with the positive x-axis, sweeping counterclockwise.

> **Notation:** The Greek letter $\theta$ (theta) is the standard symbol for an angle in mathematics and physics. You'll see it used wherever an angle needs a name.

To find that angle, we need trigonometry. Specifically, we need the right triangle hidden inside every vector.

---

### The right triangle inside every vector

Draw a vector from the origin to point (x, y). Drop a vertical line from the tip to the x-axis (down when y > 0, up when y < 0). You've just formed a right triangle:

- The **hypotenuse** is the vector itself, with length $|v|$
- The **adjacent** side runs along the x-axis, with length $x$
- The **opposite** side is the vertical drop, with length $y$

The angle θ lives at the origin, between the x-axis and the vector.

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
# Static labeled diagram of the right triangle inside Vector(3, 4)
fig_dd, ax_dd = plt.subplots(figsize=(6, 5), facecolor=BACKGROUND)
configure_canvas(fig_dd)
ax_dd.set_facecolor(BACKGROUND)
ax_dd.set_xlim(-0.4, 4.6)
ax_dd.set_ylim(-0.6, 5.0)
ax_dd.set_aspect('equal')
ax_dd.axis('off')

x, y, mag = 3, 4, 5

ax_dd.plot([0, x], [0, 0], color=PALETTE[1], lw=1.2, linestyle='--', alpha=0.65)
ax_dd.plot([x, x], [0, y], color=PALETTE[2], lw=1.2, linestyle='--', alpha=0.65)

ax_dd.annotate('', xy=(x, y), xytext=(0, 0),
    arrowprops=dict(arrowstyle='-|>', color=PALETTE[0], lw=2.5, mutation_scale=18),
    annotation_clip=False)

sq = 0.14
ax_dd.plot([x - sq, x - sq, x], [0, sq, sq], color=TEXT_DIM, lw=1.0)

ax_dd.add_patch(mpatches.Arc((0, 0), 0.9, 0.9, angle=0, theta1=0, theta2=53.13,
    color=TEXT_DIM, lw=1.2))
ax_dd.text(0.62, 0.18, 'θ', color=TEXT_DIM, fontsize=13, fontfamily='monospace')

ax_dd.text(1.5, -0.32, 'adjacent  (x = 3)',
    color=PALETTE[1], fontsize=10, fontfamily='monospace', ha='center')
ax_dd.text(3.22, 2.0, 'opposite\n(y = 4)',
    color=PALETTE[2], fontsize=10, fontfamily='monospace', ha='left', va='center')
ax_dd.text(1.1, 2.6, 'hypotenuse  |v| = 5',
    color=PALETTE[0], fontsize=10, fontfamily='monospace',
    ha='center', va='center', rotation=53, rotation_mode='anchor')

ax_dd.scatter([0], [0], color=TEXT_DIM, s=30, zorder=5)
ax_dd.text(-0.15, -0.25, 'origin', color=TEXT_DIM, fontsize=8, fontfamily='monospace', ha='center')

ax_dd.set_title('Vector(3, 4) - the right triangle inside',
    color=TEXT, fontsize=11, fontfamily='monospace', pad=10)
plt.show()
```

---

### SOH-CAH-TOA - three ratios, one angle

For any right triangle, trigonometry defines three ratios between the sides. These have names: **sine**, **cosine**, and **tangent** (abbreviated sin, cos, tan) - and they each capture a different relationship between the angle and the side lengths:

$$\sin(\theta) = \frac{\text{opposite}}{\text{hypotenuse}} = \frac{y}{|v|}$$

$$\cos(\theta) = \frac{\text{adjacent}}{\text{hypotenuse}} = \frac{x}{|v|}$$

$$\tan(\theta) = \frac{\text{opposite}}{\text{adjacent}} = \frac{y}{x}$$

Sin and cos need the hypotenuse (the magnitude $|v|$). Tan is simpler; just the ratio of the two legs, which we already know.

The mnemonic **SOH-CAH-TOA** locks in the pattern: **S**in = **O**pposite/**H**ypotenuse, **C**os = **A**djacent/**H**ypotenuse, **T**an = **O**pposite/**A**djacent.

---

### From tan to angle - the inverse

We have $\tan(\theta) = y/x$. We know y and x. We want θ.

The **inverse tangent** (arctan, also written $\tan^{-1}$) runs the relationship backwards; given the ratio, it finds the angle:

$$\theta = \arctan\!\left(\frac{y}{x}\right)$$

Think of it like square root being the inverse of squaring. arctan is the inverse of tan.

---

### Why arctan breaks - and why arctan2 fixes it

There's a catch. `arctan(y/x)` only returns angles between −90° and 90°. It can only see the *right* half of the plane. This means it confuses vectors that point in opposite directions.

`Vector(3, 4)` and `Vector(-3, -4)` both give `y/x = 4/3`. But one points upper-right, the other lower-left. Plain arctan returns the same angle for both.

`arctan2(y, x)` solves this by taking **both values separately** rather than their ratio. It checks which quadrant (x, y) falls in and returns the correct angle across all four quadrants, in the range −180° to 180°:

| Vector | arctan(y/x) | arctan2(y, x) |
|---|---|---|
| (3, 4) | 53.1° ✅ | 53.1° ✅ |
| (−3, 4) | −53.1° ❌ | 126.9° ✅ |
| (−3, −4) | 53.1° ❌ | −126.9° ✅ |
| (0, 4) | undefined ❌ | 90° ✅ |

---

### Play with it

Drag the sliders and watch how the three trig values change. Notice:
- When the vector points along the x-axis (y = 0): sin = 0, cos = 1
- When it points straight up (x = 0): cos = 0, sin = 1
- tan grows without bound as the vector approaches vertical (y/x → ∞)

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
_COL_LABEL   = '#a8c4d0'
_COL_FORMULA = '#6a8898'
_INIT_X = 3
_INIT_Y = 4

fig_dir = plt.figure(figsize=GRAPH_FIGSIZE, facecolor=BACKGROUND)
configure_canvas(fig_dir)
main_ax_dir = fig_dir.add_axes(slider_rect(1))

sl_dx = make_slider(fig_dir.add_axes([0.10, slider_y(0), 0.34, 0.030]), 'x', PALETTE[1], -6, 6, _INIT_X)
sl_dy = make_slider(fig_dir.add_axes([0.56, slider_y(0), 0.34, 0.030]), 'y', PALETTE[2], -6, 6, _INIT_Y)

_dir_ovl_ax = None

def draw_direction(val=None):
    global _dir_ovl_ax
    view = _SLIDER_LIMIT * 1.05
    main_ax_dir.clear()
    style_ax(main_ax_dir, xlim=(-view, view), ylim=(-view, view), tick_limit=_SLIDER_LIMIT)

    x, y    = int(sl_dx.val), int(sl_dy.val)
    zero    = (x == 0 and y == 0)
    mag       = 0.0 if zero else Vector(x, y).magnitude()
    theta_rad = 0.0 if zero else np.arctan2(y, x)
    theta_deg = np.degrees(theta_rad)
    mag_disp  = round(mag, 3)
    sin_v     = 0.0 if zero else round(y / mag_disp, 3)
    cos_v     = 0.0 if zero else round(x / mag_disp, 3)
    tan_v     = 0.0 if zero else (float('inf') if x == 0 else y / x)

    if not zero:
        ann = main_ax_dir.annotate('', xy=(float(x), float(y)), xytext=(0.0, 0.0),
            arrowprops=dict(arrowstyle='-|>', color=PALETTE[0], lw=2.5, mutation_scale=18),
            annotation_clip=False)
        ann.set_clip_on(True)
        main_ax_dir.plot([0, x], [0, 0], color=PALETTE[1], lw=1.5, ls='--', alpha=0.7)
        main_ax_dir.plot([x, x], [0, y], color=PALETTE[2], lw=1.5, ls='--', alpha=0.7)

        if x != 0 and y != 0:
            sq = _SLIDER_LIMIT * 0.04
            sx, sy = (1 if x > 0 else -1), (1 if y > 0 else -1)
            main_ax_dir.plot([x - sx*sq, x - sx*sq, x], [0, sy*sq, sy*sq],
                color=TEXT_DIM, lw=0.9, alpha=0.7)

        main_ax_dir.text(x / 2, -_SLIDER_LIMIT * 0.1, f'adj = {x}',
            color=PALETTE[1], fontsize=8, fontfamily='monospace', ha='center')

        opp_text  = f'opp = {y}'
        opp_off   = _SLIDER_LIMIT * 0.08
        opp_width = len(opp_text) * 0.115
        if x >= 0:
            opp_x, opp_ha = (x - opp_off, 'right') if x + opp_off + opp_width > view * 0.97 else (x + opp_off, 'left')
        else:
            opp_x, opp_ha = (x + opp_off, 'left') if x - opp_off - opp_width < -view * 0.97 else (x - opp_off, 'right')
        main_ax_dir.text(opp_x, np.clip(y / 2, -view * 0.88, view * 0.88), opp_text,
            color=PALETTE[2], fontsize=8, fontfamily='monospace', ha=opp_ha, va='center')

        hoff    = _SLIDER_LIMIT * 0.12
        py_sign = 1 if y >= 0 else -1
        h_px    = (-1 if x >= 0 else 1) * abs(np.sin(theta_rad))
        h_py    = max(abs(np.cos(theta_rad)), 0.25) * py_sign
        h_px    = h_px if abs(h_px) > 0.05 else (-0.5 if x >= 0 else 0.5)
        main_ax_dir.text(
            np.clip(x/2 + h_px*hoff, -view*0.88, view*0.88),
            np.clip(y/2 + h_py*hoff, -view*0.88, view*0.88),
            f'hyp = {mag:.2f}', color=PALETTE[0], fontsize=8, fontfamily='monospace',
            ha='center', va='center')

        if abs(theta_deg) > 1:
            arc_r = _SLIDER_LIMIT * 0.18
            t1, t2 = (0, theta_deg) if theta_deg >= 0 else (theta_deg, 0)
            main_ax_dir.add_patch(mpatches.Arc((0, 0), arc_r*2, arc_r*2, angle=0,
                theta1=t1, theta2=t2, color=PALETTE[3], lw=1.2, alpha=0.6))
            mid = np.radians(theta_deg / 2)
            main_ax_dir.text(arc_r*1.5*np.cos(mid), arc_r*1.5*np.sin(mid),
                f'{theta_deg:.1f}°', color=PALETTE[3], fontsize=8, fontfamily='monospace',
                ha='center', va='center')

    if _dir_ovl_ax is not None:
        _dir_ovl_ax.remove()
    if zero:
        _dir_ovl_ax, _ = text_overlay(fig_dir,
            [('zero vector - no direction defined', TEXT_DIM)], 1,
            view_limit=view, tick_limit=_SLIDER_LIMIT)
    else:
        tan_str = f'{tan_v:.3f}' if abs(tan_v) < 1000 else 'undef'
        _dir_ovl_ax, _ = text_overlay(fig_dir, [
            (f'sin θ = {sin_v:.3f}   (y / |v|  =  {y} / {mag_disp:.3f})', TEXT_DIM),
            (f'cos θ = {cos_v:.3f}   (x / |v|  =  {x} / {mag_disp:.3f})', TEXT_DIM),
            (f'tan θ = {tan_str}   (y / x    =  {y} / {x})', TEXT_DIM),
            (f'    θ = {theta_deg:.2f}°   (arctan2({y}, {x}))', TEXT),
        ], 1, view_limit=view, tick_limit=_SLIDER_LIMIT)

    main_ax_dir.set_title('Direction - the right triangle inside every vector', **TITLE_KW)
    main_ax_dir.set_xlim(-view, view)
    main_ax_dir.set_ylim(-view, view)
    fig_dir.canvas.draw_idle()

for _sl in [sl_dx, sl_dy]:
    _sl.on_changed(draw_direction)
draw_direction()
plt.show()
```

<details>
<summary><b>💻 Under the hood</b>: how <code style="font-family:monospace;font-size:0.9em;">angle()</code> works</summary>
<div style="padding:4px 0 4px 16px;"><p style="font-weight:600;font-size:14px;color:#b8860b;margin:16px 0 4px 0;">What angle() does</p><p style="margin:4px 0 10px 0;line-height:1.7;">The angle from the positive x-axis uses <b>arctangent</b> - the inverse of tangent. For a right triangle with sides x and y: <code style="font-family:monospace;font-size:0.9em;">tan(θ) = y/x</code>, so <code style="font-family:monospace;font-size:0.9em;">θ = arctan(y/x)</code>.</p><p style="margin:4px 0 10px 0;line-height:1.7;">We use <code style="font-family:monospace;font-size:0.9em;">arctan2(y, x)</code> rather than plain <code style="font-family:monospace;font-size:0.9em;">arctan(y/x)</code> because <code style="font-family:monospace;font-size:0.9em;">arctan</code> breaks when x is zero or negative. <code style="font-family:monospace;font-size:0.9em;">arctan2</code> handles all four quadrants correctly:</p><pre style="background:#1a2228;color:#c8d8e0;padding:12px 16px;border-left:3px solid #c8a800;border-radius:0 6px 6px 0;font-size:12px;line-height:1.6;overflow-x:auto;font-family:monospace;">&#35; arctan2 takes (y, x) - note: y first, then x
angle_radians = np.arctan2(4, 3)           # → 0.9273 radians
angle_degrees = np.degrees(angle_radians)  # → 53.13°

&#35; angle() uses this internally:
&#35;   return float(np.degrees(np.arctan2(self.y, self.x)))</pre><p style="margin:4px 0 10px 0;line-height:1.7;">Reference angles:</p><pre style="background:#1a2228;color:#c8d8e0;padding:12px 16px;border-left:3px solid #c8a800;border-radius:0 6px 6px 0;font-size:12px;line-height:1.6;overflow-x:auto;font-family:monospace;">Vector( 1,  0).angle() =   0.0°   (points right)
Vector( 0,  1).angle() =  90.0°   (points up)
Vector(-1,  0).angle() = 180.0°   (points left)
Vector( 1,  1).angle() =  45.0°   (45° diagonal)</pre></div>
</details>

+++

---

## 4. Unit vectors - pure direction, no magnitude

What if you wanted to describe *only* direction, with no information about distance?

Think of a compass needle. It tells you which way is north, but says nothing about how far north you are. The compass strips away magnitude and keeps only direction. That's a **unit vector** - a vector with length exactly 1.

This process is called **normalizing**:

$$\hat{v} = \frac{v}{|v|}$$

> **Notation:** The hat symbol $\hat{v}$ (read "v-hat") is the standard way to write a unit vector. Whenever you see a hat over a letter, it means that vector has been normalized to length 1. The hat is a promise: *this vector is pure direction.*

Divide every component by the magnitude $|v|$. The direction is preserved; the length collapses to 1.

For `Vector(3, 4)` with magnitude 5:
$$\hat{v} = \frac{(3, 4)}{5} = (0.6, 0.8)$$

+++

<details>
<summary><b>💻 Under the hood: how <code style="font-family:monospace;font-size:0.9em;">normalize()</code> works</b></summary>
<div style="padding:4px 0 4px 16px;"><p style="font-weight:600;font-size:14px;color:#b8860b;margin:16px 0 4px 0;">What normalize() does</p><p style="margin:4px 0 10px 0;line-height:1.7;">Divide every component by the magnitude. NumPy array division applies the operation to every element at once - that's what makes it work for any number of dimensions:</p><pre style="background:#1a2228;color:#c8d8e0;padding:12px 16px;border-left:3px solid #c8a800;border-radius:0 6px 6px 0;font-size:12px;line-height:1.6;overflow-x:auto;font-family:monospace;">data = np.array([3.0, 4.0])
mag  = np.linalg.norm(data)   # 5.0

&#35; Dividing a NumPy array by a scalar divides every element:
unit = data / mag             # array([0.6, 0.8]) - same direction, length = 1

&#35; normalize() uses this internally:
mag = self.magnitude()
return Vector(&#42;(self._data / mag))
&#35;             ^^ the &#42; unpacks the array back into individual arguments:
&#35;                Vector(&#42;array([0.6, 0.8])) → Vector(0.6, 0.8)
&#35;                Same pattern works for a 3D, 5D, or 100D vector.</pre><p style="font-weight:600;font-size:14px;color:#b8860b;margin:16px 0 4px 0;">In practice</p><pre style="background:#1a2228;color:#c8d8e0;padding:12px 16px;border-left:3px solid #c8a800;border-radius:0 6px 6px 0;font-size:12px;line-height:1.6;overflow-x:auto;font-family:monospace;">original:   Vector(3.0, 4.0)  |  magnitude: 5.0
normalized: Vector(0.6, 0.8)  |  magnitude: 1.0

manually: np.array([3., 4.]) / 5.0  →  array([0.6, 0.8])</pre></div>
</details>

+++

The unit circle (a circle with radius 1) is the home of all unit vectors. Every possible direction corresponds to exactly one point on it. Drag the sliders below and watch: the normalized vector always lands on the unit circle, no matter how large the original is.

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
_LIMIT  = 3
_INIT_X = 3
_INIT_Y = 3
view    = _LIMIT * 1.05

fig_norm = plt.figure(figsize=GRAPH_FIGSIZE, facecolor=BACKGROUND)
configure_canvas(fig_norm)
main_ax_norm = fig_norm.add_axes(slider_rect(1))

sl_nx = make_slider(fig_norm.add_axes([0.10, slider_y(0), 0.34, 0.030]), 'x', PALETTE[1], -3, 3, _INIT_X)
sl_ny = make_slider(fig_norm.add_axes([0.56, slider_y(0), 0.34, 0.030]), 'y', PALETTE[2], -3, 3, _INIT_Y)

# Overlay created once - updated each draw via set_text()
_, [val_v, val_vhat] = text_overlay(
    fig_norm,
    [("v  = (-3, -3)   |v| = 4.243", TEXT_DIM), ("v̂  = (-0.707, -0.707)   |v̂| = 1.0", PALETTE[4])],
    1,
    view_limit=view, tick_limit=_LIMIT,
)

def draw_normalize(val=None):
    main_ax_norm.clear()
    style_ax(main_ax_norm, xlim=(-view, view), ylim=(-view, view), tick_limit=_LIMIT)

    x, y = int(sl_nx.val), int(sl_ny.val)
    zero = (x == 0 and y == 0)

    circle_t = np.linspace(0, 2 * np.pi, 200)
    main_ax_norm.plot(np.cos(circle_t), np.sin(circle_t),
        color=TEXT_DIM, lw=1.5, ls='--', alpha=0.8)
    main_ax_norm.text(1.06, 0.08, 'unit circle\n(radius = 1)',
        color=TEXT_DIM, fontsize=8, fontfamily='monospace', alpha=0.7)

    if zero:
        main_ax_norm.text(0, 0, 'zero vector -\nno direction to normalize',
            color=TEXT_DIM, fontsize=13, fontfamily='monospace', ha='center', va='center')
        val_v.set_text('zero vector - no direction')
        val_vhat.set_text('')
    else:
        n = Vector(x, y).normalize()
        # Component guide lines go to v, not v̂ - showing v's reach in each direction
        main_ax_norm.plot([0, x], [0, 0], color=PALETTE[1], lw=1.2, ls='--', alpha=0.65, zorder=2)
        main_ax_norm.plot([x, x], [0, y], color=PALETTE[2], lw=1.2, ls='--', alpha=0.65, zorder=2)
        ann = main_ax_norm.annotate('', xy=(float(x), float(y)), xytext=(0.0, 0.0),
            arrowprops=dict(arrowstyle='-|>', color=PALETTE[0], lw=2.2, mutation_scale=14, alpha=0.65),
            annotation_clip=False)
        ann.set_clip_on(True)
        main_ax_norm.annotate('', xy=(n.x, n.y), xytext=(0.0, 0.0),
            arrowprops=dict(arrowstyle='-|>', color=PALETTE[4], lw=2.5, mutation_scale=16),
            annotation_clip=False)
        main_ax_norm.scatter([n.x], [n.y], color=PALETTE[4], s=70, zorder=8)
        val_v.set_text(f"v  = ({x}, {y})   |v| = {Vector(x, y).magnitude():.3f}")
        val_vhat.set_text(f"v̂  = ({n.x:.3f}, {n.y:.3f})   |v̂| = 1.0")

    main_ax_norm.set_title('Normalize - same direction, length always = 1', **TITLE_KW)
    main_ax_norm.set_xlim(-view, view)
    main_ax_norm.set_ylim(-view, view)
    fig_norm.canvas.draw_idle()

for _sl in [sl_nx, sl_ny]:
    _sl.on_changed(draw_normalize)
draw_normalize()
plt.show()
```

---

## Beyond 2D - the same formulas, more dimensions

Everything you've learned today works for vectors of any size. The formulas don't change; they just sum over more components.

A **3D vector** adds a third component for depth in space:

$$v = (x,\ y,\ z)$$

Magnitude is still Pythagoras, one more term under the square root:

$$|v| = \sqrt{x^2 + y^2 + z^2}$$

Beyond 3D, the letters run out. Math switches to **numbered subscripts**: $x_1, x_2, x_3, x_4, \ldots$ - so the pattern can continue to any dimension. The formula reads the same way: square each component, add them all up, take the square root.

$$|v| = \sqrt{(x_1)^2 + (x_2)^2 + (x_3)^2 + (x_4)^2 + \cdots + (x_n)^2}$$

In machine learning, a single word or image might be represented as a vector with hundreds of dimensions. A word embedding in a language model might have 768 components - $x_1$ through $x_{768}$. The magnitude formula is still the same idea.

The `Vector` class you've been using handles all of this already:

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
# 3D vector - the same class, the same methods
v3 = Vector(1, 2, 2)
print(f"3D vector:  {v3}")
print(f"magnitude:  {v3.magnitude():.4f}   (√(1² + 2² + 2²) = √9 = 3)")
print(f"normalized: {v3.normalize()}")
print()

# 5D vector - the kind that appears in machine learning
v5 = Vector(1, 0, 0, 1, 0)
print(f"5D vector:  {v5}")
print(f"magnitude:  {v5.magnitude():.4f}   (√(1² + 0² + 0² + 1² + 0²) = √2)")
print(f"normalized: {v5.normalize()}")
```

---

## What you've learned

| Concept | In plain terms | The math | The code |
| --- | --- | --- | --- |
| **Scalar** | a plain number, magnitude only, no direction | $5$, $-3.14$, $72$ | `float`, `int` |
| **Vector** | direction + magnitude | $(x_1, x_2, \ldots, x_n)$ | `Vector(x, y, ...)` |
| **Magnitude** | how far it reaches | $\sqrt{(x_1)^2 + (x_2)^2 + \cdots + (x_n)^2}$ | `v.magnitude()` |
| **Angle** | which way it points (2D) | $\arctan2(y, x)$ | `v.angle()` |
| **Unit vector** | pure direction, length = 1 | $v \;/\; \|v\|$ | `v.normalize()` |

---

## What's next - Lesson 2: Span, Linear Combinations, and Basis

You now know what a vector *is*. Lesson 2 asks what a set of vectors can *reach*.

**Linear combinations:** any vector can be built from scaled and added copies of other vectors. The scaling you saw in this lesson is the key ingredient: stretch, shrink, or reverse each vector, then add the results.

**Span:** the set of all vectors reachable by linear combinations of a given set. Two vectors pointing in independent directions can reach every point in the 2D plane. Vectors pointing in the same direction cannot - they're stuck on a line.

**Basis vectors:** a minimal set that spans a space. The standard grid (x-axis, y-axis) is one basis for 2D - but it is not the only one, and it is not special. A basis is a *choice*, and different choices reveal different structure in your data.

The coordinate system you've been using isn't fixed by nature. It is constructed from basis vectors. Lesson 2 shows what that means, why it matters, and how it connects to everything from RGB colour to word embeddings to the columns of a matrix.
