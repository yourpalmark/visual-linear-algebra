# Visual Linear Algebra

A rigorous, beautiful, interactive Linear Algebra course — built for people who think in
code and want to genuinely understand the mathematics, not just use it.

Every concept is taught three ways: the **math** (intuition before formula, always
explained from first principles), the **visuals** (beautiful, interactive, nature-inspired
widgets that let you *feel* the concept), and the **code** (actual NumPy and Matplotlib
calls, traced and explained — nothing is a black box).

---

## Who this is for

Someone who wants to *genuinely understand* Linear Algebra — not just pass a test, not
just call a library. You should be comfortable writing Python. You don't need a math
background beyond basic algebra.

This course was designed for a specific kind of student: someone who has been *using*
this mathematics without knowing it. A developer who works with ML libraries and wants to
understand what they're actually computing. A designer who senses the geometry in their
work but hasn't formalised it. An engineer who wants to go deeper than the API. A curious
person who wants to know the structure underneath the tools.

If you've ever applied a transformation matrix, computed a dot product, wondered what
an eigenvalue actually means, or used SVD without knowing why — this is where you find out.

---

## The curriculum

14 lessons, ordered to build understanding rather than just coverage. The structure
follows the geometric-first approach of 3Blue1Brown, grounded in the rigour of Strang.

| # | Notebook | Core idea |
| --- | --- | --- |
| 01 | `01_vectors.ipynb` | Direction, magnitude, components, unit vectors |
| 02 | `02_span_basis.ipynb` | Span, linear combinations, basis — the coordinate system is built, not given |
| 03 | `03_linear_transformations.ipynb` | Matrices as transformations — the central idea of the whole course |
| 04 | `04_matrix_composition.ipynb` | Matrix multiplication as composing two transformations |
| 05 | `05_determinants.ipynb` | What a transformation does to area and volume |
| 06 | `06_systems.ipynb` | Solving Ax = b — column space, null space, three cases |
| 07 | `07_four_subspaces.ipynb` | The four fundamental subspaces — the structural heart of linear algebra |
| 08 | `08_dot_product.ipynb` | Dot product, projection, and duality |
| 09 | `09_orthogonality.ipynb` | Orthogonality, Gram-Schmidt, least squares |
| 10 | `10_cross_product.ipynb` | Cross product — fully grounded by the determinant |
| 11 | `11_eigenvectors.ipynb` | Eigenvectors — directions a transformation doesn't rotate |
| 12 | `12_change_of_basis.ipynb` | Change of basis — what eigenvectors and SVD are really doing |
| 13 | `13_svd.ipynb` | Singular Value Decomposition — the capstone |
| 14 | `14_abstract_vector_spaces.ipynb` | Abstract vector spaces — the bigger picture |

---

## Quick start

You need [Python 3.14+](https://python.org) and [uv](https://docs.astral.sh/uv/).

```bash
git clone <repo-url>
cd visual-linear-algebra
uv sync
uv run jupyter lab
```

Open the notebooks in order. Each one builds on the last — the curriculum is sequenced
deliberately and the ordering matters.

---

## How each lesson works

Every concept follows the same structure:

1. **A nature or real-world analogy** — builds intuition before any formula is introduced
2. **The math** — the formula arrived at step by step, explained from first principles;
   every symbol defined, every step shown
3. **An interactive widget** — drag sliders and watch the concept respond in real time
4. **The code** — the raw NumPy and Matplotlib powering the visual, traced from API to output
5. **Where this shows up** — a real application in ML, graphics, physics, or data

Code cells are hidden by default so the visual appears immediately. Click the cell margin
to reveal the source.

---

## Running tests

The `linalg` library has a test suite that verifies the math. If tests pass, the visuals
can be trusted.

```bash
uv run pytest
```

---

## Philosophy

Nature is mathematical. The spiral of a nautilus shell follows a logarithmic curve. The
branching of a river delta obeys fractal geometry. The angle of light on a surface
determines its colour. This project takes that seriously.

Linear algebra is not a collection of techniques — it is one idea (linear transformations)
seen from many angles. The goal of this course is for that idea to feel inevitable by the
time it is named. A student who finishes this course should not just know the formulas.
They should *feel* the math.
