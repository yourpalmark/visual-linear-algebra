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

# Visual Linear Algebra
### A hands-on journey through the math of space, direction, and transformation

---

Welcome.

This series exists because most Linear Algebra resources make a choice: be rigorous *or* be intuitive. Be visual *or* be precise. Show you formulas *or* show you code.

We don't make that choice. Every concept here appears three ways:

| Layer | What it gives you |
| --- | --- |
| 🌿 **The math** | Intuition first - a real-world analogy before any symbol. Then the formula, worked step by step. |
| 🎨 **The visuals** | Interactive. Drag sliders. Watch the math respond. Feel how concepts behave. |
| 💻 **The code** | The actual NumPy and Matplotlib calls, explained. Nothing hidden in a black box. |

By the end of this series you won't just be able to *use* linear algebra - you'll understand *why* it works.

---

## How to take this course

There are two ways.

**On the website, with nothing to install.** Read each lesson as a page. The figures on the page are still pictures. To move the sliders, press **Run this lesson live** at the bottom right, then choose **Run → Run All Cells**.

**On your own computer, which is optional.** Choose this if you want to change the code, keep your work or study offline. The project's README explains the setup.

---

## Who this is for

You're comfortable writing Python. You may not have a formal math background, but you're not afraid of one. You want to understand things deeply - not just pass a test or call a function.

If you find beauty in a well-written program, in a mathematical pattern, in the way light bends through water - this is for you.

+++

---

## How to use Jupyter

This part applies when you are running a lesson, either live or on your own computer. If you are only reading, skip ahead to **What's in this series**.

If you've used Jupyter before, run all cells and skip ahead. If not - this page is your orientation.

A Jupyter notebook is made of **cells**. There are two kinds:

- **Markdown cells** (like this one) - formatted text, math notation, explanations
- **Code cells** - Python you can run, with output appearing directly below

### Step 1 - Run all cells first

**Every time you open a notebook, run all cells before doing anything else.**

Go to **`Run → Run All Cells`** in the menu above.

This sets up everything the notebook needs - imports, variables, widget callbacks. Interactive sliders won't respond until the cells have run. You only need to do this once per session.

### Step 2 - Read, play, explore

After running all cells, scroll through and interact. Drag sliders, watch things update. The code that powers each visual is hidden by default - click the small **▶** indicator on the left side of any collapsed cell to reveal it.

### Running a single cell

| Action | Shortcut |
|---|---|
| Run and move to next | `Shift + Enter` |
| Run and stay | `Ctrl + Enter` (or `Cmd + Enter` on Mac) |

### The kernel

The **kernel** is the Python process running behind the notebook. It remembers everything you've run in the current session. If you restart it, run all cells again to restore state.

---

### Try it - run the two cells below

```{code-cell} ipython3
:jupyter: {}

# Press Shift+Enter to run this cell
# The output appears directly below

print("The kernel is alive.")
print("You just ran Python inside a notebook.")

x = 42
print(f"x = {x}")
```

```{code-cell} ipython3
:jupyter: {}

# Variables persist between cells - the kernel remembers x from above
print(f"x is still {x}")
print(f"x + 1 = {x + 1}")
```

### Code is hidden by default

Throughout these notebooks, the code that powers each visual is tucked away so the reading experience stays clean. Each hidden cell shows a small **▶** indicator in the left gutter - click it to reveal the code underneath. To close it again, click the **blue vertical bar** that appears on the left side of the expanded cell.

Some hidden cells produce **interactive widgets** - sliders you can drag to watch the math respond in real time. You don't need to touch the code to use them.

**Try it** - the cell directly below is hidden. Click its **▶** to open it, then click the blue bar to close it again.

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
import ipywidgets as w
from IPython.display import display

label = w.Label(value="n = 1")
slider = w.IntSlider(value=1, min=1, max=20, description='n :')

def on_change(change):
    n = change['new']
    label.value = f"n = {n}   |   n² = {n**2}   |   √n = {n**0.5:.3f}"

slider.observe(on_change, names='value')
display(label, slider)
```

---

## What's in this series

Linear Algebra is the study of vectors and the transformations between them.
The course is 14 lessons, ordered to build understanding rather than just cover topics.
Lessons 01 and 02 are ready; the others are still being written.

```
01  Vectors
    Direction, magnitude, components, unit vectors.
    The foundation everything else is built on.

02  Span, Linear Combinations, Basis
    What can a set of vectors reach? The coordinate system
    is not given - it is constructed from basis vectors.

03  Linear Transformations and Matrices
    A matrix encodes a transformation. This is the central idea
    of the entire course. Everything else follows from here.

04  Matrix Multiplication as Composition
    Multiplying two matrices means applying one transformation
    then another. This explains why order matters.

05  The Determinant
    A single number measuring what a transformation does to area
    and volume - and whether it can be reversed.

06  Systems of Equations
    Solving Ax = b. Column space (what is reachable) and null
    space (what collapses to zero).

07  The Four Fundamental Subspaces
    Every matrix has four subspaces in two orthogonal pairs.
    The structural heart of linear algebra.

08  Dot Product and Projection
    Measuring alignment between vectors. The shadow intuition,
    and why the formula connects to angle and cosine.

09  Orthogonality, Gram-Schmidt, Least Squares
    Perpendicular bases, how to build them, and why they
    underlie regression and signal processing.

10  Cross Product
    A 3D vector perpendicular to two others - its formula
    is a determinant, fully explained here for the first time.

11  Eigenvectors and Eigenvalues
    Some vectors survive a transformation with only their
    magnitude changed. These are the eigenvectors - they
    reveal the true character of any transformation.

12  Change of Basis
    Eigenvectors are a basis. Understanding this makes both
    eigenvectors and SVD feel inevitable.

13  Singular Value Decomposition
    Any matrix decomposes into: rotate, scale, rotate.
    The foundation of image compression, PCA, and more.

14  Abstract Vector Spaces
    Functions, polynomials, and signals are also vectors.
    The ideas from the previous 13 lessons apply to all of them.
```

---

## A first taste

Here's a first taste of what this series produces.

A **rotation matrix** applied to a grid of points. Every point moves - but the structure
is preserved. Distances don't change. The grid rotates as a rigid body - it only turns, never stretches or shears.

Watch the matrix values update as you drag the slider. Those four numbers are all it
takes to rotate every point in the plane. By Lesson 3, you'll know exactly why.

```{code-cell} ipython3
---
jupyter:
  source_hidden: true
---
%matplotlib widget

import numpy as np
import matplotlib.pyplot as plt

from linalg.style import (
    make_slider, style_ax, configure_canvas, text_overlay,
    PALETTE, TEXT, TEXT_DIM, BACKGROUND,
    GRAPH_FIGSIZE, TITLE_KW, slider_rect, slider_y,
)

# Grid of points - computed once, reused on every redraw
_xs = np.linspace(-3, 3, 12)
_ys = np.linspace(-3, 3, 12)
_gx, _gy = np.meshgrid(_xs, _ys)
_pts = np.stack([_gx.ravel(), _gy.ravel()])   # shape (2, N)

_LIMIT = 4
view   = _LIMIT * 1.05   # 1.05x - required for overlay anchor correctness

fig = plt.figure(figsize=GRAPH_FIGSIZE, facecolor=BACKGROUND)
configure_canvas(fig)
ax = fig.add_axes(slider_rect(1))

sl_angle = make_slider(
    fig.add_axes([0.10, slider_y(0), 0.34, 0.030]),
    'θ', PALETTE[3], 0, 360, 40, step=5,
)

# Overlay created once - values updated inside draw() via set_text()
_ovl_ax, [_lbl, val_row1, val_row2, val_theta] = text_overlay(
    fig,
    [
        ("R(θ) =", TEXT_DIM),
        ("[ +0.000   -0.000 ]", TEXT),
        ("[ +0.000   +0.000 ]", TEXT),
        ("θ = 0°", PALETTE[3]),
    ],
    1,
    view_limit=view, tick_limit=_LIMIT,
)

def draw(val=None):
    ax.clear()
    theta = np.radians(sl_angle.val)
    c, s  = np.cos(theta), np.sin(theta)
    R     = np.array([[c, -s], [s, c]])   # 2×2 rotation matrix
    rotated = R @ _pts                    # apply R to every point at once

    style_ax(ax, xlim=(-view, view), ylim=(-view, view), tick_limit=_LIMIT)

    # Displacement lines - show how each point moves
    for i in range(0, _pts.shape[1], 15):
        ax.plot([_pts[0, i], rotated[0, i]],
                [_pts[1, i], rotated[1, i]],
                color=PALETTE[1], lw=0.8, alpha=0.3, zorder=2)

    ax.scatter(_pts[0],    _pts[1],    color=TEXT_DIM,   s=14, alpha=0.35, zorder=3)
    ax.scatter(rotated[0], rotated[1], color=PALETTE[0], s=22, alpha=0.9,  zorder=4)

    val_row1.set_text(f"[ {c:+.3f}   {-s:+.3f} ]")
    val_row2.set_text(f"[ {s:+.3f}   {c:+.3f} ]")
    val_theta.set_text(f"θ = {int(sl_angle.val)}°")

    ax.set_title('A rotation matrix applied to a grid of points', **TITLE_KW)
    fig.canvas.draw_idle()

sl_angle.on_changed(draw)
draw()
plt.show()
```

---

## Ready?

Start with **[Lesson 1: Vectors](01_vectors.ipynb)**.

Work through the lessons in order - each one builds on the last. The sequence is
deliberate: resist the temptation to skip ahead.

**When you run a lesson:** run all cells first, then read and play.
