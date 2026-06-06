# math-linear-algebra

A rigorous, beautiful, interactive Linear Algebra learning resource.

Built by a developer and fine artist who wants to truly understand the mathematics —
and built well enough that students anywhere could learn from it too.

## Who this is for

The primary author is Mark — a developer by trade and a fine artist by background
(drawing, painting, Photoshop, Illustrator). Not a designer. He uses VS Code daily.
He loves beauty and finds mathematical structure in nature: organic symmetry, spirals,
branching patterns, natural ratios. He is learning Linear Algebra seriously.

**The wider audience:** If done right, this works for any motivated student who wants
more than a dry textbook. Someone who responds to beauty, interactivity, and seeing
the math in the real world. Write to that standard.

**Primary goal:** Deep, genuine understanding of Linear Algebra.
This is part of a longer journey: Linear Algebra → Calculus → further.

## The three-layer rule

**Every concept in every notebook must have all three:**

1. **The math** — *primary focus.* Start with a nature or design analogy that builds intuition.
   Then introduce the formula. Show it working step by step. Explain why it's true, not just
   that it is true.

2. **The visuals** — beautiful, interactive. Nature-inspired palette. Organic not clinical.
   Sliders that let you *feel* how a concept works. The visual should make the math obvious.

3. **The code** — don't hide it. Show the actual numpy/matplotlib calls. The reader must be
   able to trace the full path from user-facing API to rendered output. Specifically:
   - **Trace instantiation:** when a class is introduced, show `__init__` and what gets stored.
     Don't jump straight to internals without explaining how the object was created.
   - **Trace method calls:** show that `v.show()` becomes `Vector.show(v)` — connect the
     call site to the code that runs.
   - **Comment non-obvious library calls inline.** Anything a reader couldn't guess from the
     name alone gets a comment explaining what it does — not what the code does (the code
     shows that), but what the *function* does.
   - **Introduce any non-obvious variable or object before it's used.** If a term appears in
     code without having been explained, a reader is left to guess. Don't make them guess.

If a notebook teaches math without beautiful visuals → not done.
If it shows pretty pictures without explaining the math → not done.
If it uses library methods without tracing how they connect to the user-facing code → not done.

## Structure

```
linalg/         — math + visualization library (numpy + matplotlib)
notebooks/      — the lessons. This is where learning happens.
tests/          — verify the math so the visuals can be trusted
```

## Lesson progression

```
01_vectors.ipynb                — direction, magnitude, components, unit vectors
02_vector_operations.ipynb      — addition, scaling, dot product, projection
03_vector_spaces.ipynb          — span, linear independence, basis, dimension
04_matrices.ipynb               — matrix structure, operations, matrix-vector multiplication
05_linear_transformations.ipynb — rotation, scaling, shear — what matrices do to space
06_systems_of_equations.ipynb   — Gaussian elimination, row reduction, solutions
07_determinants.ipynb           — area, volume, invertibility
08_eigenvectors.ipynb           — directions that survive a transformation unchanged
09_orthogonality.ipynb          — Gram-Schmidt, orthonormal bases, least squares
10_svd.ipynb                    — Singular Value Decomposition, the deepest idea here
```

The progression is deliberate: lessons 1–5 build geometric intuition, lessons 6–7 build
computational tools, lessons 8–10 bring everything together into the ideas that appear
most in the real world (ML, graphics, data science, physics).

Each notebook follows this structure per concept:
- Nature/design analogy → builds intuition before the formula
- The math, worked through step by step (not just stated)
- Interactive widget to play with it
- The raw code that powers the visualization, explained
- Where this shows up in the real world

## Code quality — good code, not just modern code

This project teaches code alongside math. The code must be exemplary — not just syntactically
current, but genuinely well-written. A student reading this should learn good habits, not just
correct ones.

**Self-documenting code:**
- Names should express intent. `head` and `tail` over `xy` and `xytext`. `ORIGIN` over `(0, 0)`.
- If you need a comment to explain what a name means, the name is wrong.
- No magic numbers or values — give them a name that explains what they represent.
- Functions and methods should do one thing. If you're reaching for "and" to describe what
  something does, it should probably be two things.

**Comments explain WHY, not WHAT:**
- The code shows what's happening. Comments explain why a decision was made, or what a
  non-obvious thing actually does (e.g. a library function with a surprising behaviour).
- Exception: in notebooks, comments on library calls explain what the function does —
  because readers may not know the library. This is educational context, not code smell.

**Code sections are collapsible — math flows uninterrupted:**
- "Under the hood" sections are **markdown cells** containing a native HTML `<details>` element.
- Collapsed by default. Click the summary line to expand. No widgets, no extensions needed.
- Do NOT use `w.Accordion` or `IPython.display` — `<details>` is simpler and more reliable.

**Generating `<details>` HTML — always use `notebooks/_html.py`:**
- All style constants, helper functions (`h`, `p`, `c`, `pre`, `wrap`, `details`), and
  the `esc()` function live in `notebooks/_html.py`. Import from there, don't re-derive.
- Never use heading tags (`<h4>`, `<h3>`, etc.) — Jupyter's CSS makes them oversized.
  Use `h()` which renders as a styled `<p>`.
- Never put a dark background on inline `<code>` — it looks like a black box against
  JupyterLab's light UI. Use `c()` which applies monospace font only.
- Always use `pre()` for code blocks, never raw `<pre>` — `pre()` calls `esc()` automatically.
- `esc()` is not optional. Jupyter's markdown renderer processes content inside `<pre>` tags:
  - `#` at the start of a line → rendered as an H1 heading (giant text)
  - `<` and `>` → interpreted as HTML tags (breaks rendering)
  - `**text**` → rendered as bold (e.g. `x**2` becomes `x2`)
  `esc()` prevents all three by HTML-encoding `&`, `<`, `>`, `*`, and leading `#`.

**Interactive widgets — output above, controls below:**
- Always `display(output, controls)` — never `display(controls, output)`.
- The user looks at the visual first, then reaches for the slider. The layout should
  match that natural reading order.

**Consistency:**
- One way to do a thing, done the same way everywhere. If vectors are drawn with `tail`/`head`
  in one method, they're drawn with `tail`/`head` in all methods.
- Naming conventions don't drift across files.

**Prefer native solutions over custom ones:**
- Before building something, ask: does the platform already do this?
- A native HTML element, a built-in Jupyter feature, a standard library function — these
  are always preferable to a custom widget, helper function, or workaround.
- Custom solutions add maintenance burden, break in unexpected ways, and obscure intent.
  Native solutions are documented, understood, and trusted.
- The `<details>` element instead of a widget accordion is the model example: one line of
  HTML, works everywhere, no Python required.

**No unnecessary complexity:**
- The simplest correct solution. Don't abstract until the pattern has appeared at least three
  times and the abstraction makes things clearer, not just shorter.
- Future-proofing and hypothetical flexibility are not reasons to add complexity now.

## Code standards — always current, never dated

The code must also be modern. This is separate from being well-written — both matter.

**Python version:** Target the current stable release. As of this writing: **Python 3.14**.
Update `pyproject.toml` and `.python-version` when a new stable ships.

**Forward references:** `from __future__ import annotations` is included in library files
for PEP 563 lazy evaluation. On 3.14 this is redundant (PEP 649 makes it the default),
but it keeps the code compatible with 3.13 and does no harm.

**Known environment note:** Python 3.14 + ipykernel occasionally emits "Task was destroyed
but it is pending" warnings on kernel shutdown (page refresh). These are cosmetic — the
notebook works correctly. Always run all cells after a kernel restart.

**Type hints — always, and always modern:**
- All function signatures must have full type annotations (parameters and return types)
- Use `X | Y` for unions, never `Union[X, Y]` or `Optional[X]`
- Use `list[str]`, `tuple[float, float]`, `dict[str, int]` — never the `typing` module capitalised versions
- Return `-> None` explicitly on methods that return nothing
- Python 3.14 evaluates annotations lazily (PEP 649) — no string forward references (`"Vector"`) needed
- Use `numpy.typing.NDArray[np.float64]` for NumPy arrays, not plain `np.ndarray`

**Imports:**
- All imports at the top of the file — never inside functions or methods
- Standard library first, then third-party, then local — one blank line between each group

**NumPy 2.x:**
- Use `np.float64` not `np.float_` (removed in NumPy 2.0)
- Declare explicit `dtype=np.float64` when constructing arrays
- Use `numpy.typing` for array type annotations

**General:**
- Docstrings lead with a nature/art/code analogy, math notation comes after
- `show()` methods = standalone terminal use
- Notebooks = the real learning environment (ipywidgets for interactivity)
- Tests cover math correctness — if tests pass, the visuals can be trusted

**Before adding any new code, ask:** would a student reading this in 2025+ recognise it
as idiomatic Python? If not, fix it first.

## Running things

```bash
uv run pytest                             # verify the math
uv run jupyter lab                        # open all lessons
uv run jupyter lab notebooks/01_vectors.ipynb   # open a specific lesson
```
