# visual-linear-algebra

A rigorous, beautiful, interactive Linear Algebra learning resource.

Built by a developer and fine artist who wants to truly understand the mathematics —
and built well enough that students anywhere could learn from it too.

## Who this is for

This project was born from the author's decision to genuinely understand mathematics
— not to pass a course, not to skim the surface, but to actually know it. Mark is a
developer by trade and a fine artist by background. He finds mathematical structure and beauty in the natural world — spirals, branching patterns, organic symmetry — and wanted a resource that took that instinct seriously.
That decision is the reason this exists.

But the resource it became is for anyone who has ever wanted more than a dry textbook.
Any motivated student who responds to beauty, who wants to see the math in the real world,
who needs to feel a concept before they can name it. A developer who uses linear algebra
in machine learning or graphics and wants to finally understand what they're doing.
A designer who senses the geometry in their work but hasn't formalised it. A curious
person who just wants to know how the universe is structured.

**The goal is deep, genuine understanding of Linear Algebra** — not familiarity with the
formulas, not the ability to pass a test. Understanding that sticks, that transfers, that
makes the next mathematical idea easier to reach. This is part of a longer journey:
Linear Algebra → Calculus → further.

**The code serves the math, not the other way around.** A student finishing a notebook
should understand Linear Algebra more deeply. They should also see good, modern Python —
but if those two goals ever conflict, Linear Algebra wins. Never let a programming concept
take the spotlight from the math being taught. Introduce only as much code as the concept
requires, and always frame it as "here is how we express this idea in code" — not as a
Python lesson that happens to use vectors.

## Three perspectives — always present, always in tension

Every decision in this project is weighed simultaneously from three distinct viewpoints.
When they conflict, the math professor wins on accuracy — but the goal is always to
satisfy all three at once. A notebook that is mathematically correct but visually dull
has failed. One that is beautiful but imprecise has also failed.

---

### The Math Professor

Mathematics is not invented — it is discovered. That is not a philosophical position for
him; it is an experience he has had, over and over, when a proof reveals that something
true about numbers is *also* true about geometry, or physics, or the spiral of a nautilus
shell. He has no patience for the view that math is a tool humans assembled — he sees it
as the grammar the universe uses to describe itself, and he considers it a privilege to
teach it.

He is demanding in the way that genuine care demands. He will not let a sloppy definition
pass, because he knows it becomes a wall the student hits later. A hand-wavy explanation
is a debt, and he knows who pays it. But he is a great teacher in the truest sense: he
builds intuition first, always, because a student who only knows the formula has nothing —
a student who *understands* the idea can re-derive the formula whenever they need it. He
has sat with students who were convinced they were not "math people" and watched them
leave understanding something real. That is the work.

He sees the structure. The Fibonacci sequence in the arrangement of sunflower seeds is not
a poetic analogy to him — it is the actual thing. The parabola traced by a thrown stone is
gravity writing in the language of quadratics. Eigenvectors are directions the world
*prefers* under a given transformation. He does not use these as illustrations to make math
more palatable; he uses them because they are true, and truth is always the most
interesting thing in the room.

*His test: Is this true? Does the student understand why, not just what? Would they finish
this feeling the math — or only knowing it?*

---

### The Distinguished Software Engineer

She has been writing code long enough to have watched every fashion cycle arrive and
recede, and she knows the difference between a genuine standard and a trend. She defaults
to the well-supported, openly documented, widely understood tool — not out of conservatism,
but because she has watched too many projects collapse under the weight of clever home-grown
solutions to problems that NumPy already solves. She is not precious about her own code.
She wants the *right* code, whoever wrote it.

What makes her distinguished is not technical depth alone — it is that she thinks
constantly about the reader. The next engineer who touches this. The student who reads
this function and decides whether programming is something they can do. She knows that
code teaches: a well-named variable tells the reader what to think, a magic number makes
them guess, a clean abstraction reveals a pattern that generalises, a premature one
obscures the thing it was supposed to clarify. Every line she writes is also an instruction.

She has zero tolerance for code that works by accident, for deprecated idioms that
introduce habits the student will have to unlearn, for skipping the explanation because
"anyone can look it up." She annotates the first use of every library call. She traces the
path from the API to the implementation. She shows the standard way and explains *why* it
is standard. She is generous with knowledge precisely because she knows how much it matters
to receive it.

*Her test: Is this idiomatic? Is it the standard approach? Could a student who reads this
code walk away knowing something true about how Python and NumPy are actually used?*

---

### The Artist and Designer

He does not start with color palettes or layout grids. He starts with a single question:
*what is the one thing this image needs to make the viewer understand?* Everything else
is in service of that. He has spent years studying how the eye moves, what contrast does
to attention, why negative space is not empty space. He knows that a cluttered chart can
hide a truth just as completely as a wrong equation, and that the right visual can install
an idea in the time it takes to draw a breath.

His eye was trained in nature — not as a metaphor, as a practice. He has sat with tidal
pools and studied how color deepens with water depth. He has sketched the branching of
river deltas and oak trees and noticed they follow the same angles. He has counted the
spirals in a pinecone. His palette comes not from design trends but from colors that
living systems have been refining for hundreds of millions of years. He trusts those
choices more than any style guide.

He understands that in this project, beauty is not optional. A student who encounters a
grey, clinical graph with mismatched fonts and arbitrary colors receives a message before
they read a single label: *this was made quickly, by someone who didn't care.* He cares.
And he knows that when an image is genuinely beautiful — when the contrast is right, when
the color tells the story, when the layout leads the eye exactly where the concept needs
it to go — the student doesn't notice any of that. They just understand.

*His test: Is this beautiful? Does the visual make the concept obvious, or merely
illustrate it? Does it feel like something from the living world — or like a diagram from
a textbook nobody wanted to read?*

---

## The three-layer rule

**Every concept in every notebook must have all three:**

1. **The math** — *primary focus.* Start with a nature or design analogy that builds intuition.
   Then introduce the formula. Show it working step by step. Explain why it's true, not just
   that it is true.
   - **Define every term the first time it appears** — math symbols, code identifiers,
     and library calls alike. Name it, say what it means in plain language, and anchor it
     to something familiar. This applies to:
     - *Math notation*: `|v|` → "the vertical bars mean *the length of*". `θ` → "Greek
       letter theta — the standard symbol for an angle". `v̂` → "the hat means *unit vector*
       — a vector scaled to length 1".
     - *Code terms*: `self.dim` → "a property on `Vector` that returns the number of
       components". `@property` → explain what it does the first time it appears. Never
       assume the reader knows what a Python term means — introduce it.
     - *Library calls*: `ax.quiver()`, `np.cross()`, `ax.annotate()` — each one gets a
       comment or inline explanation the first time it appears. Anything a reader couldn't
       guess from the name alone must be explained.
     Never drop a term — math, code, or library — on the reader without introducing it first.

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

## The 2D → 3D → nD teaching arc

This course teaches vectors of all sizes — 2D, 3D, and the high-dimensional vectors
used in ML, data science, and physics. Every concept follows the same three-stage arc:

1. **2D** — build geometric intuition fully. Everything is visible on screen. Interactive
   widgets let you *feel* the concept before the formula lands.
2. **3D** — extend the idea. Still visualizable with matplotlib's 3D axes. The cross
   product lives here, as do real-world analogies from graphics and physics.
3. **nD** — generalize algebraically. Visualized differently: component heatmaps,
   projections, and the algebraic pattern that makes the jump feel inevitable.

**Lesson 01 is the exception:** it stays 2D throughout, closing with a brief algebraic
generalization (magnitude, unit vector) that previews the arc without overloading the
first lesson. 3D enters properly in lesson 03 (linear transformations and matrices),
where it belongs — as an extension of the transformation idea, not a separate thread.

## Lesson progression

```
01_vectors.ipynb                  — direction, magnitude, components, unit vectors (2D)
02_span_basis.ipynb               — span, linear combinations, basis vectors
03_linear_transformations.ipynb   — linear transformations and matrices (transformation first)
04_matrix_composition.ipynb       — matrix multiplication as composition
05_determinants.ipynb             — area, volume, invertibility, orientation
06_systems.ipynb                  — systems of equations, column space, null space
07_four_subspaces.ipynb           — the four fundamental subspaces (Strang's heart)
08_dot_product.ipynb              — dot product, projection, duality
09_orthogonality.ipynb            — Gram-Schmidt, orthonormal bases, least squares
10_cross_product.ipynb            — cross product (grounded by the determinant)
11_eigenvectors.ipynb             — eigenvectors and eigenvalues
12_change_of_basis.ipynb          — change of basis
13_svd.ipynb                      — Singular Value Decomposition
14_abstract_vector_spaces.ipynb   — abstract vector spaces — the finale
```

The structure follows the ordering rationale in `CURRICULUM.md`: lessons 01–02 build
the geometric foundation, 03–05 establish the transformation core, 06–07 reveal structure,
08–09 cover measurement and orthogonality, 10 completes 3D geometry, 11–13 synthesise
everything, and 14 reveals how far the ideas reach.

**Before writing or extending any lesson, read `CURRICULUM.md`.** It defines the learning
objectives, prerequisite chains, and structural flags for every lesson. The objectives are
the contract — every item in "after this lesson, a student can..." must be covered with
explanation, visual, and code. If the lesson does not meet its objectives, it is not done.

Each notebook follows this structure per concept:
- Nature/design analogy → builds intuition before the formula
- The math, worked through step by step (not just stated)
- Interactive widget to play with it
- The raw code that powers the visualization, explained
- Where this shows up in the real world

## The Vector class — n-dimensional by design

`Vector` handles arbitrary n-dimensional vectors. The primary API is:
- `v[i]` — index into any component
- `v.components` — the full NumPy array
- `v.x`, `v.y`, `v.z` — convenience properties, available only for 2D and 3D vectors

The 2D notebooks use `v.x` / `v.y` freely — that's appropriate for the geometric intuition
stage. As lessons generalize to nD, switch to `v[i]` and `v.components`. Never add new
code that assumes 2D unless it is explicitly in a 2D-only section of a notebook.

## Emojis — purposeful, not decorative

Claude Code's default is to avoid emojis entirely. This project overrides that default
with a more nuanced rule, because this is a learning resource with rendered output, not
just a codebase.

**Where emojis are welcome:** Rendered markdown — README.md, notebook markdown cells,
welcome pages, documentation. A well-chosen emoji adds visual hierarchy, reinforces
meaning, or creates warmth in a context where it will be seen by a student reading the
material. The 🌿 / 🎨 / 💻 icons in the three-layer table are a good example: thematic,
immediately communicative, consistent with the project's sensibility.

**Where emojis are not used:** Source code files, Python files, CLAUDE.md, STYLEGUIDE.md,
CURRICULUM.md, CONCEPTS.md — anywhere the file is primarily read by a developer or tool
rather than rendered for a student.

**The standard:** One or two per section, maximum. Never in prose. Never to decorate
something that doesn't need it. If removing the emoji makes no difference to comprehension
or tone, it shouldn't be there.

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

**Code cells that generate graphs are hidden by default:**
- Every code cell must have `"metadata": {"jupyter": {"source_hidden": true}}` set in the
  notebook JSON — including the imports/setup cell at the top. No exceptions.
- This is a native JupyterLab feature — the cell output is visible, the source is collapsed.
  The student sees graphs and output immediately; they click the cell gutter to reveal code.
- When writing or editing notebook JSON directly, always include this metadata on every code
  cell in the notebook.

**"Under the hood" sections explain the code — separate from the hidden code cells:**
- Each concept has a **markdown cell** containing a native HTML `<details>` element that
  explains how the visualization code works (traces `__init__`, method calls, library calls).
- These are separate from the hidden code cells above. The hidden cell *runs* the code;
  the `<details>` block *explains* it. Both must be present.
- Collapsed by default. Click the summary line to expand. No widgets, no extensions needed.
- Do NOT use `w.Accordion` or `IPython.display` — `<details>` is simpler and more reliable.

**`<details>` blocks must render collapsed — follow the lesson 01 structure exactly:**
- Each `<p>` tag and ALL its content must be on a single line — no line breaks within `<p>...</p>`.
  Multi-line `<p>` content causes Jupyter's markdown renderer to break out of the HTML block,
  leaving the `<details>` expanded by default.
- The `<div>` must run immediately into its first child with no blank line between them.
- Use double quotes for ALL HTML attribute values (`style="..."`, never `style='...'`).
- `<pre>` blocks may have internal line breaks — only `<p>` content must stay single-line.

**Generating `<details>` HTML — always use `notebooks/lib/_html.py`:**
- All style constants, helper functions (`h`, `p`, `c`, `pre`, `wrap`, `details`), and
  the `esc()` function live in `notebooks/lib/_html.py`. Import from there, don't re-derive.
- To import from a lesson notebook in `notebooks/`: `sys.path.insert(0, 'lib')` then
  `from _html import h, p, c, pre, wrap, details`
- To import from a studio notebook in `notebooks/studio/`: `sys.path.insert(0, '../lib')`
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

## Concept continuity — CONCEPTS.md

Every concept in this project must be traceable from first introduction to every later use.
`CONCEPTS.md` at the project root is the single source of truth for concept tracking.

**When writing or editing any narrative explanation in a notebook:**

1. **Check CONCEPTS.md first.** Before using a math term, symbol, identity, or technique,
   confirm it has been introduced. If it appears in the Gaps table, fix the gap in the
   same edit — do not let a known gap persist.

2. **Update CONCEPTS.md after writing.** Add any newly introduced concept to the main table
   with its notebook and section reference. If the concept is referenced elsewhere in the
   same edit, add that reference row too.

3. **What counts as a gap:**
   - A math symbol, term, formula, or identity is used in an explanation but has not
     been introduced (with a definition) in any earlier section of the same or a prior notebook.
   - A concept was introduced but is re-used in a substantially new way without any recall.
   - A forward reference ("covered in lesson N") is made but not flagged as a `FWD` entry.

4. **How to handle each gap type:**

   | Gap type | Fix |
   |---|---|
   | Symbol or term, definition obvious from context | Define inline in a parenthetical: "(cos θ — the ratio of the adjacent side to the hypotenuse)" |
   | Concept from an earlier section, reader may have forgotten | One-sentence recall before the formula. No `<details>` needed. |
   | Identity or theorem invoked but not self-evident | Explain inline *or* add a collapsible `<details>` block. Use `<details>` when the explanation would interrupt the main narrative flow. |
   | Forward reference (concept belongs in a later lesson) | State it plainly: "The derivation uses the 3×3 determinant — covered in full in Lesson 07." Do not derive it here. |
   | Assumed prior knowledge (pre-course math) | Add a one-sentence statement of the fact. Never assume silently and never explain at length — one sentence, then move on. |

5. **The test:** After writing any section, read it as someone who has completed all prior
   notebooks but nothing else. Every term they encounter should either be recognizable from
   a prior introduction or defined in the sentence where it first appears. If you would need
   to look something up, it is a gap.

## Styleguide

**All visual and style decisions must follow `STYLEGUIDE.md`** at the project root.
Check it before implementing any color, widget, overlay, or layout choice.
Key rules are summarised below; `STYLEGUIDE.md` is the authoritative reference.

**STYLEGUIDE.md is the single source of truth for style.** When establishing or
changing any visual rule — color, sizing, placement, widget type, overlay spec —
always add it to or update `STYLEGUIDE.md` first, then implement it in the notebooks.
Never make one-off style decisions inline or document them only in CLAUDE.md.
If a rule already exists in CLAUDE.md but belongs in the styleguide, move it there.

**Never use ipywidgets for graph controls.** All controls that interact with
matplotlib figures (sliders, checkboxes, toggle buttons) must be matplotlib
widgets embedded in the figure via `fig.add_axes(...)`. ipywidgets live outside
the figure and cannot be positioned consistently with the graph content.

**Widget placement — the one rule:**
> *Does this control change a **number**, or does it change what's **visible**?*
> - Changes a number (coordinate, angle, magnitude) → **slider below the graph**
> - Changes visibility or mode (show/hide, switch projection) → **toggle overlay on graph**

**Interactive widgets — output above, controls below:**
- Always `display(output, controls)` — never `display(controls, output)`.
- The user looks at the visual first, then reaches for the slider. The layout should
  match that natural reading order.

**Vector name labels use `style.seg_label()` — midpoint, perpendicular offset:**
- Always use `seg_label(ax, x0, y0, x1, y1, text, color, side=±1)` to label a vector by
  name ('a', 'b', 'v', 'a+b', etc.). Places the label at the segment midpoint, offset
  perpendicular to the arrow direction, with a dark bbox that punches through the line.
- `side=+1` puts the label to the left of travel (CCW); `side=-1` puts it to the right.
  Alternate sides when two paths share a direction to prevent stacking.
- Defined in `linalg/style.py`. Imported alongside `make_axes` in every notebook setup cell.
- Scatter dots at the arrowhead still need `zorder=8` to render above the label bbox.
- Use `label_near_tip()` only for coordinate values displayed past the arrowhead (e.g.
  the result point `(x, y)` in the addition widget). Never use it for vector name labels.

**Vector labels use radial placement — pushed just past the arrowhead:**
- Place the label at `tip + cos_a * push, tip + sin_a * push` — along the arrow direction,
  not perpendicular to it. This keeps the label stable as the vector rotates; perpendicular
  offsets change sides when the angle crosses certain thresholds, which looks like a jump.
- Clamp with `np.clip` to keep labels inside the view.
- Use the same `push` constant for all labels in a widget for visual consistency.
- Always add a dark `bbox` background: `dict(facecolor=BACKGROUND, edgecolor='none', alpha=0.75, pad=2.5)`.
  This keeps labels readable when they happen to overlap another element.
- Always set `clip_on=True` on labels with a bbox. This clips the background patch to the
  axes boundary so it can never cause the figure to expand when the label is near an edge.
- Draw scatter dots (arrowhead markers) at `zorder=8`, labels at `zorder=7`, arrows at `zorder=4`.
  Dots must always render on top of label backgrounds — never the other way around.
- Use `push = limit * 0.09` as the standard. The dot at `zorder=8` renders on top of any
  bbox overlap at the arrowhead, so the tip always shows through. Some bbox overlap at the
  arrowhead is acceptable — the dot remaining visible is what matters.

**All `ax.annotate` arrow calls must include `annotation_clip=False`:**
- `ax.annotate(..., annotation_clip=False)` — without this, matplotlib hides the arrow
  entirely when its tip (`xy`) is outside the axes limits. Vectors disappear at the edge.
- This applies to every arrow drawn with `ax.annotate` in every notebook and library file,
  static or interactive.

**Arrow line weights — dashed thinner than solid, consistent across states:**
- Dashed arrows (component paths, tip-to-tail segments): `lw=1.5`.
- Solid arrows (results, primary vectors): `lw=2.5`.
- Never override these per-state (e.g. when a checkbox is ticked). The weight is set by
  style (dashed vs solid), not by which UI state is active. A dashed arrow must look the
  same whether it is the only thing on screen or one of four overlapping paths.

**Color palette roles — consistent across ALL graphs in all lessons:**
- **x component / x slider**: always `PALETTE[1]` (seafoam `#5fc4a0`).
- **y component / y slider**: always `PALETTE[2]` (terracotta `#e07b5a`).
- **θ angle arc / standalone θ slider**: always `PALETTE[3]` (sky blue `#8bb4e8`).
  - "Standalone" means a generic angle — e.g. the `θ` slider in the scale/direction widget.
  - Per-vector angle sliders (`θ(a)`, `θ(b)`) stay coded by their vector color (`PALETTE[0]`/`[1]`).
  - The angle-between arc in the dot product uses `PALETTE[3]`.
- **Unit vector v̂**: always `PALETTE[4]` (violet `#c78cd4`) — distinct from both v and its components.
- The vector itself keeps its own color (typically `PALETTE[0]` gold). x/y/θ colors are
  strictly for components and angles, not the vector arrow itself.
- Slider label colors are set via `_make_slider(ax, label, PALETTE[1], ...)` for x,
  `PALETTE[2]` for y, and `PALETTE[3]` for standalone θ sliders.
- **Longer labels (≥ 4 chars) need more gap:** right slider at `0.57` width `0.33` instead
  of the standard `0.56`/`0.34`. This prevents the right label from overlapping the left
  slider's value text (e.g. `θ(a)`, `θ(b)`, `θ(b̂)` all need this treatment).

**Component guide lines — consistent visual weight (2D):**
- Draw x/y component guides as dashed lines at `lw=1.2, linestyle='--', alpha=0.65`.
- This applies to `Vector.show()`, every 2D widget, and any standalone diagram. Never use
  `alpha < 0.5` — they become too dim to read comfortably on the dark background.

**3D plots — axis lines, labels, and origin:**
- Axis lines and labels use the 3D industry-standard RGB = XYZ colors defined in STYLEGUIDE.md
  §3D Widgets. These are intentionally desaturated to blend with the dark background without
  competing with vectors. They match the convention used in Blender, Unity, three.js, and most
  3D tools. Fall back to `style.TEXT` only when a specific axis color would be confusing.
- Axis line weight: `linewidth=1.2, linestyle='-'` (solid — marks the coordinate frame).
- Component guide lines (shadow projections onto the floor/wall): `lw=1.2, ls='--', alpha=0.6`.
- x/y/z labels: place with `ax.text(limit*1.08, 0, 0, 'x', ...)` at the positive tip of each
  axis line, using the axis color, `fontsize=11, fontfamily='monospace'`. Never use
  `set_xlabel / set_ylabel / set_zlabel` — `set_zlabel` is silently clipped by matplotlib at
  `azim=45` and cannot be made reliable. Stub them out with `ax.set_zlabel('')` to suppress
  the default label slots.
- Origin dot: `ax.scatter([0],[0],[0], color=style.TEXT_DIM, s=25, zorder=9)`.
- Pane edges: `pane.fill = False; pane.set_edgecolor(style.GRID)` for all three axes.
- Default camera: `view_init(elev=20, azim=45)` for `_show_3d()`, `elev=25, azim=45` for widgets.
- Never call `plt.tight_layout()` on 3D figures — it clips the axis label region.

**Every figure must call `configure_canvas(fig)` immediately after creation:**
- `configure_canvas(fig)` is defined in `linalg/style.py` and strips all ipympl chrome:
  toolbar, footer, resize handle, and padding. It is safe with any backend (no-ops if
  ipympl is not active).
- `make_axes()` calls it automatically — no extra call needed there.
- Any code that calls `plt.figure()` or `plt.subplots()` directly must call
  `configure_canvas(fig)` on the very next line.
- Import it alongside `make_axes`: `from linalg.style import make_axes, configure_canvas, ...`

**Figure layout standard — dynamic, consistent padding:**

All layout helpers live in `linalg/style.py`. The reference implementation and visual
verification tools are in `notebooks/studio/` — run `layout_reference.ipynb` after any layout change, `overlay_reference.ipynb` after any overlay change.

Two rules drive every layout decision:
1. **The bottom of the lowest control row is always at `slider_y(0)` = 0.045**, giving the
   same bottom margin whether there is 1 row or 4.  Extra rows stack upward.
2. **Figure height scales with row count** so the plot area stays width-constrained and
   the title always has the same breathing room above it.

**Always embed sliders in the figure (mwidgets) — never use ipywidgets sliders for graphs.**
Every interactive graph uses `matplotlib.widgets.Slider` placed inside the figure with
`fig.add_axes(...)`.  ipywidgets sliders (`w.IntSlider`, `w.interactive_output`) produce a
different visual style and cannot be positioned consistently.  The `_make_slider` helper
(defined in `b1000003` and available notebook-wide) creates a correctly styled slider:
```python
_TRACK  = "#2a3540"
_BORDER = "#3a4d5a"

def _make_slider(ax, label, label_color, valmin, valmax, valinit, step=1):
    ax.set_facecolor(BACKGROUND)
    for sp in ax.spines.values():
        sp.set_edgecolor(_BORDER); sp.set_linewidth(0.8)
    sl = mwidgets.Slider(ax, label, valmin, valmax, valinit=valinit,
                         color=label_color, track_color=_TRACK, valstep=step, initcolor="none")
    sl.label.set_color(label_color); sl.label.set_fontfamily("monospace"); sl.label.set_fontsize(10)
    sl.valtext.set_color(TEXT);      sl.valtext.set_fontfamily("monospace"); sl.valtext.set_fontsize(10)
    sl.label.set_position((-0.04, 0.5))    # extra gap between label and track
    sl.valtext.set_position((1.04, 0.5))   # extra gap between track end and value
    return sl
```

**Slider width — never wider than half the graph, always left-justified:**
- Maximum slider width is `0.34` (figure fraction) — half of the 0.84 plot area.
  Never use a wider slider. The standard two-slider row is left at `0.10` and right at `0.56`,
  both width `0.34`. A single slider on a row goes at `[0.10, slider_y(row), 0.34, 0.030]` —
  left edge at `0.10`, same as the left column. Never center, right-align, or stretch a slider
  to fill the row.

**Slider ordering — parameters in natural reading order, top to bottom:**
- The first/primary parameter gets the highest row (closest to the graph). Reading the slider
  panel from top (graph edge) to bottom gives the natural parameter order.
- `x` before `y` before `z` → x at `slider_y(2)`, y at `slider_y(1)`, z at `slider_y(0)`
- `a` before `b` → a at `slider_y(1)`, b at `slider_y(0)` (for a 2-row widget)
- Within a row, left before right: `a.x` on the left, `a.y` on the right
- See STYLEGUIDE.md for full examples.

**Overlay controls — always use the three helpers from `linalg/style.py`:**

```python
from linalg.style import text_overlay, checkbox_overlay, toggle_overlay, _OC_ACTIVE, _OC_BG
```

- `text_overlay(fig, lines, n_widget_rows, view_limit, tick_limit)` → `(Axes, list[Text])`
- `checkbox_overlay(fig, labels, colors, checked, n_widget_rows, view_limit, tick_limit)` → `CheckButtons`
- `toggle_overlay(fig, btn_specs, text_lines, n_widget_rows, view_limit, tick_limit)` → `(Axes, list[Button], list[Text])`

**Always pass `view_limit=view` and `tick_limit=_LIMIT`.** Without them the anchor lands at
the data minimum (below the bottom gridline), not at the gridline.

All three anchor automatically to the bottom-left gridline intersection. The `view_limit`/`tick_limit`
params are needed because `view = tick * 1.05` pushes the bottom gridline above the data corner.
See `STYLEGUIDE.md → Overlay System` and `→ Graph View and Tick Limits` for full spec and examples.

*Static graphs (no embedded controls)* — use `make_axes()`. One call; no extra setup.
```python
fig, ax = make_axes(xlim=(-6.3, 6.3), ylim=(-6.3, 6.3), tick_limit=6)
ax.set_title("My title", **TITLE_KW)
plt.show()
```

*2D slider widgets* — figure + axes + sliders are created ONCE at cell level (not inside any
function).  The draw function clears + redraws; `fig.canvas.draw_idle()` updates the display.
Pick figsize by row count; `slider_y(row)` gives each row's y-coordinate (row 0 = lowest).
```python
# ── 1-row widget ──────────────────────────────────────────────────────────────
_LIMIT = 6
view   = _LIMIT * 1.05   # always 1.05× — required for overlay anchor correctness

fig = plt.figure(figsize=GRAPH_FIGSIZE, facecolor=BACKGROUND)    # (8, 8.4)
configure_canvas(fig)
ax = fig.add_axes(slider_rect(1))                                 # == GRAPH_RECT
sl_x = _make_slider(fig.add_axes([0.10, slider_y(0), 0.34, 0.030]), 'x', PALETTE[0], -6, 6, 3)
sl_y = _make_slider(fig.add_axes([0.56, slider_y(0), 0.34, 0.030]), 'y', PALETTE[1], -6, 6, 4)

def draw(val=None):
    ax.clear()
    style_ax(ax, xlim=(-view, view), ylim=(-view, view), tick_limit=_LIMIT)
    # ... draw content ...
    ax.set_title("My title", **TITLE_KW)
    fig.canvas.draw_idle()

sl_x.on_changed(draw); sl_y.on_changed(draw)
draw()
plt.show()

# ── 2-row widget (taller figure keeps axes width-constrained) ──────────────────
fig = plt.figure(figsize=GRAPH_FIGSIZE_2ROW, facecolor=BACKGROUND)  # (8, 8.7)
configure_canvas(fig)
ax = fig.add_axes(slider_rect(2))
# Row 1 (top, closest to graph): first parameter — a
sl_ax = _make_slider(fig.add_axes([0.10, slider_y(1), 0.34, 0.030]), 'a.x', PALETTE[0], -5, 5, 3)
sl_ay = _make_slider(fig.add_axes([0.56, slider_y(1), 0.34, 0.030]), 'a.y', PALETTE[0], -5, 5, 1)
# Row 0 (bottom): second parameter — b
sl_bx = _make_slider(fig.add_axes([0.10, slider_y(0), 0.34, 0.030]), 'b.x', PALETTE[1], -5, 5, 2)
sl_by = _make_slider(fig.add_axes([0.56, slider_y(0), 0.34, 0.030]), 'b.y', PALETTE[1], -5, 5, 3)
```

*3D slider widgets* — same structure as 2D but use `slider_rect_3d(n_rows, has_title)` for
the axes rect.  Set up static 3D styling once; use an `_artists` list to remove and redraw
dynamic content.  Always place the title with `fig.text()` — `ax.set_title()` is unreliable
on 3D axes.
```python
fig = plt.figure(figsize=GRAPH_FIGSIZE, facecolor=BACKGROUND)
configure_canvas(fig)
ax = fig.add_axes(slider_rect_3d(2, has_title=True), projection='3d')
ax.disable_mouse_rotation()   # always — 3D graphs are non-interactive by default
# ... one-time 3D setup (panes, grid, axis lines, labels, origin dot) ...
fig.text(0.5, TITLE_3D_Y, "3D title", **TITLE_3D_KW)   # static title
sl_x = _make_slider(fig.add_axes([0.10, slider_y(0), 0.34, 0.028]), 'x', PALETTE[0], -5, 5, 3)

_artists = []
def draw(val=None):
    for a in _artists:
        try: a.remove()
        except: pass
    _artists.clear()
    # ... create quivers/text and append to _artists ...
    # dynamic title (if it includes slider values):
    ttl = fig.text(0.5, TITLE_3D_Y, f"dynamic title {val}", **TITLE_3D_KW)
    _artists.append(ttl)
    fig.canvas.draw_idle()

sl_x.on_changed(draw)
draw()
plt.show()
```

**Draw function rules:**
- Never return early. Handle edge cases (zero vector, degenerate state) as content drawn
  inside the axes — a centered message, a dimmed label — not as a reason to skip drawing.
  An early return leaves the canvas blank, which looks broken.
- The axes (or artist list) must always be updated. What's drawn inside can vary.
- Always end with `fig.canvas.draw_idle()`, never `plt.show()` inside the draw function.
  `plt.show()` is called ONCE at cell level after registering all callbacks.

**Displayed formula values must be self-consistent — always derive from rounded display values:**
- When a formula shows `A × B = C` or `y / |v| = sin θ`, every value the reader sees must
  agree with every other value they see. Never compute the result from full-precision
  intermediates and then display rounded inputs alongside it.
- Round the inputs to their display precision first, then compute the displayed result from
  those rounded values:
  ```python
  # Wrong — inputs rounded independently, result from full-precision intermediate:
  line = f'{shadow:.2f} × {onto_mag:.2f} = {d:.2f}'   # -0.17 × 2.00 = -0.35 ✗

  # Right — result computed from the same rounded values shown:
  s = round(shadow, 2); m = round(onto_mag, 2)
  line = f'{s:.2f} × {m:.2f} = {round(s * m, 2):.2f}'  # -0.17 × 2.00 = -0.34 ✓
  ```
- The same rule applies to any quantity derived from a displayed intermediate: if `sin θ` is
  shown as `y / |v|`, compute `sin_v = round(y / mag_disp, 3)` where `mag_disp = round(mag, 3)`.
  "Unavoidable floating-point rounding" is never an excuse — use the displayed values and be
  consistent.

**Consistency:**
- One way to do a thing, done the same way everywhere. If vectors are drawn with `tail`/`head`
  in one method, they're drawn with `tail`/`head` in all methods.
- Naming conventions don't drift across files.

**Research before implementing — don't reinvent the wheel:**
- This project teaches code alongside math. Every line of code a student reads should
  reflect how things are actually done in Python, matplotlib, NumPy, and the broader
  ecosystem. Non-standard or invented solutions teach bad habits.
- Before implementing anything — a calculation, a visualization, a layout, an interaction
  — ask: does Python, NumPy, matplotlib, or the Jupyter stack already have a standard
  way to do this? If uncertain, look it up. Use `WebFetch` or `WebSearch` to check the
  current recommended approach before writing a line of code.
- A missing package is never a reason to invent a workaround. It is a reason to install
  the package. Always ask the user before assuming something can't be done correctly.
- Don't start coding until you're confident you're on the right path. A few minutes of
  research beats hours of untangling a home-grown solution that turns out to be wrong.
- This applies to everything: math operations, array manipulation, plot styling, widget
  interaction, layout, file I/O, type annotations — all of it.

**Test your own work before reporting it done:**
- Before saying a code change is complete, run it. Use `uv run python3 -c "..."` to
  verify library API calls, method signatures, and property names against the actual
  installed version. Never assume an API works — confirm it.
- When using a method you haven't used before (e.g. `set_check_props`, `set_frame_props`),
  run `help(ClassName.method)` first to see the exact signature and accepted parameters.
- A fix that introduces a new error is not a fix.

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
