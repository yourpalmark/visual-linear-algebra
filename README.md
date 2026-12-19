# Visual Linear Algebra

A rigorous, beautiful, interactive Linear Algebra course built for people who think in
code and want to genuinely understand the mathematics, not just use it.

Every concept is taught three ways: the **math** (intuition before formula, always
explained from first principles), the **visuals** (beautiful, interactive, nature-inspired
widgets that let you *feel* the concept), and the **code** (actual NumPy and Matplotlib
calls, traced and explained, nothing is a black box).

---

## Start learning

There are two ways to take this course.

### Read it on the website (nothing to install)

**[Open the course](https://yourpalmark.github.io/visual-linear-algebra/)**

Read each lesson in your browser. The figures on the page are still pictures. To move the sliders, press **Run this lesson live** at the bottom right, then choose **Run → Run All Cells**.

### Run it on your own computer (optional)

Choose this if you want to change the code, keep your work or study offline.

You need [Python 3.14+](https://python.org) and [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/yourpalmark/visual-linear-algebra.git
cd visual-linear-algebra
uv sync
uv run jupytext --sync notebooks/*.md   # builds the notebooks JupyterLab opens
uv run jupyter lab
```

Open the notebooks in `notebooks/` in order. Each one builds on the last; the curriculum is sequenced
deliberately and the ordering matters.

---

## Who this is for

Someone who wants to *genuinely understand* Linear Algebra, not just pass a test, not
just call a library. You should be comfortable writing Python. You don't need a math
background beyond basic algebra.

This course was designed for a specific kind of student: someone who has been *using*
this mathematics without knowing it. A developer who works with ML libraries and wants to
understand what they're actually computing. A designer who senses the geometry in their
work but hasn't formalised it. An engineer who wants to go deeper than the API. A curious
person who wants to know the structure underneath the tools.

If you've ever applied a transformation matrix, computed a dot product, wondered what
an eigenvalue actually means, or used SVD without knowing why. This is where you find out.

---

## The curriculum

14 lessons, ordered to build understanding rather than just coverage. The structure
follows the geometric-first approach of 3Blue1Brown, grounded in the rigour of Strang.

| # | Notebook | Core idea | Ready |
| --- | --- | --- | --- |
| 01 | `01_vectors.md` | Direction, magnitude, components, unit vectors | Yes |
| 02 | `02_span_basis.md` | Span, linear combinations, basis - the coordinate system is built, not given | Yes |
| 03 | `03_linear_transformations.md` | Matrices as transformations - the central idea of the whole course |  |
| 04 | `04_matrix_composition.md` | Matrix multiplication as composing two transformations |  |
| 05 | `05_determinants.md` | What a transformation does to area and volume |  |
| 06 | `06_systems.md` | Solving Ax = b - column space, null space, three cases |  |
| 07 | `07_four_subspaces.md` | The four fundamental subspaces - the structural heart of linear algebra |  |
| 08 | `08_dot_product.md` | Dot product, projection, and duality |  |
| 09 | `09_orthogonality.md` | Orthogonality, Gram-Schmidt, least squares |  |
| 10 | `10_cross_product.md` | Cross product - fully grounded by the determinant |  |
| 11 | `11_eigenvectors.md` | Eigenvectors - directions a transformation doesn't rotate |  |
| 12 | `12_change_of_basis.md` | Change of basis - what eigenvectors and SVD are really doing |  |
| 13 | `13_svd.md` | Singular Value Decomposition - the capstone |  |
| 14 | `14_abstract_vector_spaces.md` | Abstract vector spaces - the bigger picture |  |

---

## How each lesson works

Every concept follows the same structure:

1. **A nature or real-world analogy:** builds intuition before any formula is introduced
2. **The math:** the formula arrived at step by step, explained from first principles;
   every symbol defined, every step shown
3. **An interactive widget:** drag sliders and watch the concept respond in real time
4. **The code:** the raw NumPy and Matplotlib powering the visual, traced from API to output
5. **Where this shows up:** a real application in ML, graphics, physics, or data

Code cells are hidden by default so the visual appears immediately. Click the cell margin
to reveal the source.

---

## Running tests

The `linalg` library has a test suite that verifies the math. If tests pass, the visuals
can be trusted.

```bash
uv run pytest
```

The same command also checks every lesson's structure and runs each one top to bottom, so a
lesson that breaks is caught before you meet it.

---

## For contributors

The lessons are plain-text [MyST markdown](https://jupytext.readthedocs.io/en/latest/formats-markdown.html#myst-markdown)
files in `notebooks/`; that is what you edit and review. The `.ipynb` files beside them are
generated and ignored by git, so re-running a lesson never shows up as a change.

Before sending a change, run the same checks CI runs:

```bash
uv run ruff check . && uv run ruff format --check . && uv run mypy && uv run pytest
uv run pre-commit install   # once, to run the fast checks on every commit
```

The conventions follow the [Scientific Python Development Guide](https://learn.scientific-python.org/development/).

---

## Philosophy

Nature is mathematical. The spiral of a nautilus shell follows a logarithmic curve. The
branching of a river delta obeys fractal geometry. The angle of light on a surface
determines its colour. This project takes that seriously.

Linear algebra is not a collection of techniques; it is one idea (linear transformations)
seen from many angles. The goal of this course is for that idea to feel inevitable by the
time it is named. A student who finishes this course should not just know the formulas.
They should *feel* the math.
