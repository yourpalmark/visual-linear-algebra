# Visual Linear Algebra

An interactive, visual approach to learning Linear Algebra — built for people who think in code and feel in beauty.

Every concept is taught three ways: the **math** (intuition first, formula second), the **visuals** (beautiful, interactive, nature-inspired), and the **code** (the actual NumPy and Matplotlib calls, explained). Nothing is a black box.

<p align="center">
  <img src="assets/screenshot_2d.png" width="48%" alt="2D vector addition" />
  &nbsp;
  <img src="assets/screenshot_3d.png" width="48%" alt="3D cross product" />
</p>

---

## Who this is for

Someone who wants to *genuinely understand* Linear Algebra — not just pass a test or use a library. You should be comfortable writing Python. You don't need a math background. You do need curiosity.

This project is designed so that a motivated student anywhere could pick it up and walk away with real understanding.

---

## What's inside

| Notebook | Topic |
| --- | --- |
| `00_welcome.ipynb` | How to use this series, how Jupyter works, your first visual |
| `01_vectors.ipynb` | Vectors — direction, magnitude, unit vectors |
| `02_vector_operations.ipynb` | Addition, scaling, dot product, projection |
| `03_vector_spaces.ipynb` | Span, linear independence, basis, dimension |
| `04_matrices.ipynb` | Matrix structure, operations, matrix-vector multiplication |
| `05_linear_transformations.ipynb` | What matrices do to space — rotation, scaling, shear |
| `06_systems_of_equations.ipynb` | Gaussian elimination, row reduction, solutions |
| `07_determinants.ipynb` | Area, volume, and whether a transformation is reversible |
| `08_eigenvectors.ipynb` | The directions that survive a transformation unchanged |
| `09_orthogonality.ipynb` | Perpendicularity, Gram-Schmidt, least squares |
| `10_svd.ipynb` | Singular Value Decomposition — decomposing any transformation to its essence |

---

## Quick start

You need [Python 3.14+](https://python.org) and [uv](https://docs.astral.sh/uv/).

```bash
git clone <repo-url>
cd math-linear-algebra
uv sync
uv run jupyter lab
```

Jupyter will open in your browser. **Open `notebooks/00_welcome.ipynb` first** — it explains how to use the series, walks you through Jupyter basics, and gives you a first taste of what's ahead before you dive into the lessons.

---

## How each lesson is structured

Every concept appears three times:

1. **The math** — a nature or real-world analogy builds intuition before any formula is introduced. Then the formula, worked through step by step.
2. **The visuals** — an interactive widget lets you drag sliders and watch the concept respond in real time.
3. **The code** — the raw NumPy and Matplotlib that powers the visualization, explained line by line.

---

## Running tests

The `linalg` library has a test suite that verifies the math. If tests pass, the visuals can be trusted.

```bash
uv run pytest
```

---

## Philosophy

Nature is mathematical. The spiral of a nautilus shell follows a logarithmic curve. The branching of a river delta obeys fractal geometry. The angle at which light hits a surface determines its color. This project takes that seriously — the goal is not just to learn formulas, but to see why they're true and where they live in the world.
