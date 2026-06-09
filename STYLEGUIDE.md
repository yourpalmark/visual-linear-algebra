# Visual Styleguide — visual-linear-algebra

Every notebook cell must follow this guide. When in doubt, check here first.

---

## Color System

### Named colors (from `linalg/style.py`)

| Constant | Hex | Role |
|---|---|---|
| `BACKGROUND` | `#12161a` | Figure and axes background |
| `TEXT` | `#c8d8e0` | Primary text, bright labels |
| `TEXT_DIM` | `#5a7080` | Secondary text, formula labels, dim arcs |
| `AXIS` | `#2e3d4a` | Zero-axis lines |
| `GRID` | `#283a48` | Grid lines |

### Palette roles — strict, never reassigned

| Constant | Hex | Role |
|---|---|---|
| `PALETTE[0]` | `#f0b844` | Gold — primary vectors (v, a, sv, the "subject" vector) |
| `PALETTE[1]` | `#5fc4a0` | Seafoam — x component, x slider label, vector b |
| `PALETTE[2]` | `#e07b5a` | Terracotta — y component, y slider, a+b result, a−b result |
| `PALETTE[3]` | `#8bb4e8` | Sky blue — angle θ arc, standalone θ slider; angle-between arc in dot product |
| `PALETTE[4]` | `#c78cd4` | Violet — unit vector v̂, projection shadow, b−a result |
| `PALETTE[5]` | `#e8c87a` | Warm sand — reserved / b−a path intermediate |

### Slider and overlay chrome

| Constant | Hex | Used for |
|---|---|---|
| `TRACK` / `_TRACK` | `#2a3540` | Slider track background |
| `BORDER` / `_BORDER` | `#3a4d5a` | Slider border |
| `_OC_BG` | `#1a2228` | Overlay background |
| `_OC_BORDER` | `#3a4d5a` | Overlay border |
| `_OC_ACTIVE` | `#2a3540` | Active toggle button background |

---

## Typography

- **Font**: `fontfamily='monospace'` everywhere — labels, values, overlay text, titles
- **Slider labels and values**: `fontsize=10`
- **Overlay text, legend, small labels**: `fontsize=9`
- **Arc/angle labels, component side-labels**: `fontsize=8`
- **Titles**: use `TITLE_KW` → `color=TEXT, fontsize=11, fontfamily='monospace', pad=10`
- **3D titles**: use `fig.text(0.5, TITLE_3D_Y, ..., **TITLE_3D_KW)` — never `ax.set_title()` on 3D axes

---

## Arrow and Line Weights

| Type | `lw` | `linestyle` | Used for |
|---|---|---|---|
| Primary / result vector | `2.5` | `solid` | Results (a+b, a−b), unit vectors, scaled sv |
| Origin vectors | `2.5` | `solid` | a and b at their home positions |
| Moved / negated copies | `1.5` | `dashed` | Tip-to-tail moved copies, −b, −a |
| Component guide lines | `1.2` | `dashed` | x/y dashes from origin to tip |
| Reference / faded | `1.6` | `solid`, `alpha=0.6` | b̂ direction line in projection |
| 3D axis lines | `1.2` | `solid` | x/y/z axis through origin — matches 2D zero-line weight |
| 3D component shadows | `1.2` | `dashed`, `alpha=0.6` | Floor/wall projection guides |

Component guide lines always: `lw=1.2, ls='--', alpha=0.65`

**Never override line weight based on UI state.** The weight is set by style (dashed vs solid), not by which checkbox is ticked or which mode is active. A dashed arrow must look the same whether it is the only thing on screen or one of four overlapping paths.

---

## Widget Placement — Formal Rule

### The decision test

> **"Does this control change a number, or does it change what's visible?"**
>
> - **Changes a number** (coordinate, angle, magnitude, scale) → **slider below**
> - **Changes visibility or mode** (show/hide path, switch projection direction) → **toggle overlay on graph**

### Sliders (always below the graph)

- Embedded in figure via `fig.add_axes([left, slider_y(row), width, height])`
- Standard x position: `left=0.10` (left slider) or `left=0.56` (right slider)
- **Maximum width: `0.34`** — never more than half the 0.84 plot area. A lone slider on a row still goes at `[0.10, slider_y(row), 0.34, height]`, left-aligned. No full-row wide sliders.
- Labels ≥ 4 chars: right slider at `0.57`, width `0.33` (extra gap prevents value-text overlap)
- Slider label is positioned at `(-0.04, 0.5)` in axes fraction and value text at `(1.04, 0.5)` — these are set in `_make_slider` to give clearance between the thumb at extremes and the label/value text.
- Height: `0.030` for 2D widgets, `0.028` for 3D
- Color: label color matches what the slider controls (x → PALETTE[1], y → PALETTE[2], θ → PALETTE[3], per-vector → that vector's color)
  - "Standalone θ" = a generic angle slider (e.g. the θ slider in the scale/direction widget) → PALETTE[3]
  - Per-vector angle sliders (`θ(a)`, `θ(b)`) → coded by their vector's color, not PALETTE[3]
- Use `_make_slider()` helper for consistent styling

### Slider ordering — parameters in natural reading order

Controls should appear in the order a student would naturally encounter them: **the first/primary parameter occupies the highest row** (closest to the graph). Reading the slider panel from top to bottom mirrors reading the parameter list left to right.

- `x` before `y` before `z` → x at highest row, z at row 0 (bottom)
- `a` before `b` before `c` → a at highest row, c at row 0
- `x₁` before `x₂` → x₁ at the higher row
- Within a single row, left comes before right (x on the left, y on the right)

```python
# 3 rows: x/y/z on separate rows — x is top, z is bottom
sl_x = _make_slider(fig.add_axes([0.10, slider_y(2), 0.34, 0.028]), 'x', ...)  # top
sl_y = _make_slider(fig.add_axes([0.10, slider_y(1), 0.34, 0.028]), 'y', ...)  # middle
sl_z = _make_slider(fig.add_axes([0.10, slider_y(0), 0.34, 0.028]), 'z', ...)  # bottom

# 2 rows: two vectors — a is top row, b is bottom row
sl_ax = _make_slider(fig.add_axes([0.10, slider_y(1), 0.34, 0.030]), 'a.x', ...)  # top-left
sl_ay = _make_slider(fig.add_axes([0.56, slider_y(1), 0.34, 0.030]), 'a.y', ...)  # top-right
sl_bx = _make_slider(fig.add_axes([0.10, slider_y(0), 0.34, 0.030]), 'b.x', ...)  # bottom-left
sl_by = _make_slider(fig.add_axes([0.56, slider_y(0), 0.34, 0.030]), 'b.y', ...)  # bottom-right
```

### Toggle buttons / checkboxes — use the overlay helpers

**Never use ipywidgets (w.ToggleButtons, w.Checkbox, etc.) for graph controls.**
All overlay controls must be matplotlib widgets inside the figure.

---

## Overlay System

**Visual reference: `notebooks/studio/`** — run `overlay_reference.ipynb` after any overlay change, `layout_reference.ipynb` after any layout change. These are the single source of truth for what correct overlays and layouts look like.

All overlays are created with three helpers from `linalg/style.py`:

```python
from linalg.style import text_overlay, checkbox_overlay, toggle_overlay
```

Each helper places a dark box anchored to the **graph bottom-left corner at the level of the bottom-most horizontal gridline**. The anchor accounts for two things automatically:
1. `set_aspect('equal')` centers square content above the axes rect bottom
2. The `1.05×` view padding means the bottom gridline is above the content corner

Both corrections depend on `view_limit` and `tick_limit` being passed — see required parameters below.

### Three content types

| Helper | Returns | Use when |
|---|---|---|
| `text_overlay(fig, lines, n_widget_rows, ...)` | `(Axes, list[Text])` | Info text — update values via `texts[i].set_text(...)` |
| `checkbox_overlay(fig, labels, colors, checked, n_widget_rows, ...)` | `CheckButtons` | Show/hide toggles — call `.get_status()` to read, `.on_clicked()` for callback |
| `toggle_overlay(fig, btn_specs, text_lines, n_widget_rows, ...)` | `(Axes, list[Button], list[Text])` | Mode-switch buttons + optional updatable info text |

**Required parameters (all three helpers):**
- `lines` / `text_lines` — `list[tuple[str, color]]`, ordered top to bottom
- `btn_specs` — `list[tuple[str, bool]]` — `(label, is_initially_active)`, left to right
- `n_widget_rows` — number of slider rows in the widget (determines y anchor)

**Always pass for interactive widgets:**
- `view_limit=view` — the graph's ylim extent (e.g. `6.3` for `ylim=(-6.3, 6.3)`)
- `tick_limit=_LIMIT` — the tick_limit passed to `style_ax`

**Optional:**
- `is_3d=True` — for 3D axes (no centering offset applied)

### Usage examples

```python
_LIMIT = 6
view   = _LIMIT * 1.05  # always 1.05× — see "Graph View and Tick Limits" above

# Plain text (static — no view/tick params needed for static diagrams)
_, [t] = text_overlay(fig, [('|v| = 4.243', TEXT)], 1)

# Plain text (interactive widget — always pass view_limit + tick_limit)
_, [mag_t] = text_overlay(fig, [('|v| = ...', TEXT)], 1,
                           view_limit=view, tick_limit=_LIMIT)
# ...in draw():
mag_t.set_text(f'|v| = {mag:.3f}')

# Checkboxes — different colors per label
cb = checkbox_overlay(fig, ['show v̂', 'show guides'],
                       [PALETTE[4], PALETTE[1]], [False, False], 1,
                       view_limit=view, tick_limit=_LIMIT)
# ...in draw(): if cb.get_status()[0]: ...

# Toggle buttons + updatable text
_bg, [btn_a, btn_b], [line1_t, line2_t] = toggle_overlay(
    fig,
    [('a onto b', True), ('b onto a', False)],
    [('dot product = shadow × |b|', TEXT_DIM), ('a · b = ...', TEXT)],
    2,
    view_limit=view, tick_limit=_LIMIT,
)
# ...in draw():
line2_t.set_text(f'a · b = {s:.2f} × {m:.2f} = {round(s*m,2):.2f}')
```

### Updating toggle button visual state

`toggle_overlay` sets initial active/inactive styling. When the user clicks, update with `btn.ax.set_facecolor(...)`:

```python
_mode = ['a onto b']   # mutable state container

def _sync():
    active = _mode[0]
    btn_a.ax.set_facecolor(_OC_ACTIVE if active == 'a onto b' else _OC_BG)
    btn_b.ax.set_facecolor(_OC_ACTIVE if active == 'b onto a' else _OC_BG)
    btn_a.label.set_color(TEXT     if active == 'a onto b' else TEXT_DIM)
    btn_b.label.set_color(TEXT     if active == 'b onto a' else TEXT_DIM)
```

Import `_OC_ACTIVE` and `_OC_BG` from `linalg.style` to match the colors `toggle_overlay` uses internally.

### One overlay, never multiple

Content always lives in **one overlay box**, never split across multiple. The content can be 1, 2, or 3 rows. If you need buttons AND text, use `toggle_overlay` with `text_lines`; don't place a separate `text_overlay` next to it.

---

## Figure Setup

**Every figure must call `configure_canvas(fig)` immediately after creation.**

`configure_canvas(fig)` is defined in `linalg/style.py` and strips all ipympl chrome: toolbar, footer, resize handle, and padding. It is safe with any backend (no-ops if ipympl is not active).

- `make_axes()` calls it automatically — no extra call needed there.
- Any code that calls `plt.figure()` or `plt.subplots()` directly must call `configure_canvas(fig)` on the very next line.
- Import alongside `make_axes`: `from linalg.style import make_axes, configure_canvas, ...`

---

## Figure Layout (from `linalg/style.py`)

| Constant | Value | Description |
|---|---|---|
| `GRAPH_FIGSIZE` | `(8, 8.4)` | 1-row slider widget |
| `GRAPH_FIGSIZE_2ROW` | `(8, 8.7)` | 2-row slider widget |
| `GRAPH_FIGSIZE_3ROW` | `(8, 9.0)` | 3-row slider widget |
| `GRAPH_RECT` | `[0.08, 0.120, 0.84, 0.830]` | Static graph (no controls) |
| `slider_rect(1)` | `[0.08, 0.120, 0.84, 0.830]` | 1-row interactive widget |
| `slider_rect(2)` | `[0.08, 0.164, 0.84, 0.786]` | 2-row interactive widget |
| `slider_rect(3)` | `[0.08, 0.208, 0.84, 0.742]` | 3-row interactive widget |
| `slider_y(0)` | `0.045` | y-position of bottom slider row (first in code, last parameter) |
| `slider_y(1)` | `~0.090` | y-position of second slider row |
| `slider_y(2)` | `~0.134` | y-position of third slider row (top, first parameter) |

The **bottom of the lowest control row is always `slider_y(0) = 0.045`**, giving the same bottom margin for any row count.

---

## Graph View and Tick Limits — strict ratio rule

**Every interactive widget must use `view = tick_limit * 1.05`.** No other multiplier.

```python
_LIMIT = 6           # tick_limit — the highest tick on each axis
view   = _LIMIT * 1.05  # 6.3 — the actual xlim/ylim extent

style_ax(ax, xlim=(-view, view), ylim=(-view, view), tick_limit=_LIMIT)
```

This 1.05× ratio is load-bearing for overlay positioning. The overlay helpers anchor
at the bottom-left gridline intersection, which is computed as:
`(view - tick) / (2 × view)` above/right of the content corner.
If the ratio is different for different widgets, their overlays land at visually
inconsistent positions — the overlay appears to float further inside the graph.

**Why 1.05× specifically:** gives 5% breathing room past the outermost tick so arrows
and labels near the max magnitude don't clip against the axes edge, while keeping the
bottom-left tick visually at the corner of the graph.

**`tick_limit` must be an integer.** `style_ax` computes `max_tick = math.ceil(tick_limit)`,
so a non-integer (e.g. `5.5`) silently produces ticks at ±6. matplotlib then **expands
`ylim` to ±6** to include those ticks, regardless of the `ylim` you set. The overlay
anchor formula breaks because it uses the `tick_limit` you passed, not the actual displayed
range. Always use whole numbers: `_LIMIT = 5`, `_LIMIT = 6`, never `_LIMIT = 5.5`.

**When calling overlay helpers, always pass `view_limit` and `tick_limit`:**

```python
cb = checkbox_overlay(fig, labels, colors, checked, n_widget_rows,
                       view_limit=view, tick_limit=_LIMIT)
```

Without these, the overlay anchors to the axes rect bottom (the data minimum),
which sits below the bottom gridline and looks wrong.

---

## Static Diagrams (no controls)

Use `make_axes()` — one call, no extra setup:

```python
fig, ax = make_axes(xlim=(-6.3, 6.3), ylim=(-6.3, 6.3), tick_limit=6)
ax.set_title('My title', **TITLE_KW)
plt.show()
```

---

## Draw Function Rules

1. **Never return early** — handle edge cases (zero vector, degenerate state) as content drawn inside the axes (a centered message, a dimmed label).
2. **Always end with** `fig.canvas.draw_idle()` — never `plt.show()` inside a draw function.
3. **For widgets with overlay patches**: call `ax.autoscale(False)` after `style_ax`, and re-call `ax.set_xlim / set_ylim` at the end to prevent patches from expanding the view.
4. **Prefer artist-list pattern** for widgets with static overlays (overlay box created once, dynamic arrows tracked in `_artists` list and removed on each draw) — avoids `ax.clear()` causing the static overlay to shift.

---

## Arrow Clipping

**All `ax.annotate` arrow calls must include `annotation_clip=False`:**

Without this, matplotlib hides the arrow entirely when its tip (`xy`) is outside the axes
limits — vectors disappear at the edge. This applies to every arrow drawn with `ax.annotate`
in every notebook and library file, static or interactive.

---

## Vector Tip Labels (radial placement)

Place tip labels along the arrow direction, not perpendicular to it. This keeps the label
stable as the vector rotates; perpendicular offsets jump sides when the angle crosses
certain thresholds.

```python
push = limit * 0.09
angle = np.arctan2(vy, vx)
lx = np.clip(tip_x + np.cos(angle) * push, -view, view)
ly = np.clip(tip_y + np.sin(angle) * push, -view, view)
ax.text(lx, ly, 'v', ..., bbox=dict(facecolor=BACKGROUND, edgecolor='none', alpha=0.75, pad=2.5),
        clip_on=True, zorder=7)
```

- Always add a dark `bbox` background — keeps labels readable against other elements.
- Always set `clip_on=True` — prevents bbox from expanding the figure at the edges.
- Draw order: arrows `zorder=4`, labels `zorder=7`, scatter dots at arrowhead `zorder=8`.
  The dot must always render on top of the label background; some bbox overlap at the tip is fine.

---

## Segment Labels (`seg_label`)

```python
seg_label(ax, x0, y0, x1, y1, text, color, side=±1, pad_fraction=0.05)
```

- Returns the `Text` artist — capture it if using artist-list pattern
- `side=+1` → label to the left of travel direction
- `side=-1` → label to the right
- Alternate sides when two vectors share a path to avoid stacking
- `pad_fraction=0.05` is standard; increase to `0.08` for crowded areas
- Use `seg_label` for **vector name labels** ('a', 'b', 'v', 'a+b', etc.) — always
- Use `label_near_tip()` only for **coordinate values** displayed past the arrowhead (e.g. the result point `(x, y)` in the addition widget) — never for vector name labels

---

## 3D Widgets

### Axis colors — follow the 3D industry standard (RGB = XYZ)

| Axis | Hex | Name |
|---|---|---|
| x | `#8a5252` | Muted red |
| y | `#528a65` | Muted green |
| z | `#5265a0` | Muted blue |

Use these for axis lines **and** their labels. This matches the convention used in Blender, Unity, three.js, and most 3D tools — students who have seen any 3D software will already know it. The colors are intentionally desaturated so they blend with the dark background and don't compete visually with the vectors drawn on top. Apply these wherever possible; fall back to `TEXT` only when a specific axis color would be confusing in context.

### Grid lines — use `_axinfo`, not `ax.grid(color=...)`

`ax.grid(color=...)` is **silently ignored** in 3D axes. Set grid color exclusively via `_axinfo`:

```python
for pane in [ax.xaxis.pane, ax.yaxis.pane, ax.zaxis.pane]:
    pane.fill = False; pane.set_edgecolor(GRID)
ax.grid(True)
for axis in [ax.xaxis, ax.yaxis, ax.zaxis]:
    axis._axinfo['grid']['color']     = GRID
    axis._axinfo['grid']['linewidth'] = 0.6
    axis._axinfo['grid']['linestyle'] = '-'
```

`pane.fill = False` makes the pane walls transparent (the dark axes background shows through). `pane.set_edgecolor(GRID)` colors the outer box edges. The `_axinfo` block is the only way to control grid line color in 3D.

### Axis lines — linewidth matches 2D zero lines

```python
_X_COLOR = '#8a5252'
_Y_COLOR = '#528a65'
_Z_COLOR = '#5265a0'

for xs, ys, zs, color in [
    ([-limit, limit], [0, 0], [0, 0], _X_COLOR),
    ([0, 0], [-limit, limit], [0, 0], _Y_COLOR),
    ([0, 0], [0, 0], [-limit, limit], _Z_COLOR),
]:
    ax.plot(xs, ys, zs, color=color, lw=1.2, ls='-')
lbl = limit * 1.08
ax.text(lbl, 0,   0,   'x', color=_X_COLOR, fontsize=11, fontfamily='monospace', ha='center', va='center')
ax.text(0,   lbl, 0,   'y', color=_Y_COLOR, fontsize=11, fontfamily='monospace', ha='center', va='center')
ax.text(0,   0,   lbl, 'z', color=_Z_COLOR, fontsize=11, fontfamily='monospace', ha='center', va='center')
```

`lw=1.2` matches the 2D zero-axis line weight (`axhline`/`axvline`). Do not use `zorder` on 3D line plots — matplotlib 3D uses a painter's algorithm (depth sort by centroid) that ignores `zorder`, and setting it causes unpredictable rendering order.

- **Component guide lines match axis colors** — x → `_X_COLOR` (#8a5252), y → `_Y_COLOR` (#528a65), z → `_Z_COLOR` (#5265a0). Never use the vector color or a generic color for component guides. This also applies to 2D: x guide → `PALETTE[1]` (seafoam), y guide → `PALETTE[2]` (terracotta).
- Component guides: `lw=1.2, ls='--', alpha=0.6`
- **Always draw all three component lines** — x, y, and z. Use the **parallel-to-axis** pattern so no guide overlaps the axes themselves:
  ```python
  # gx: parallel to x-axis at y=vy — shows x extent without overlapping the x-axis
  gx, = ax.plot([0, vx], [vy, vy], [0, 0],  color=_X_COLOR, lw=1.2, ls='--', alpha=0.6)
  # gy: parallel to y-axis at x=vx — shows y extent without overlapping the y-axis
  gy, = ax.plot([vx, vx], [0, vy], [0, 0],  color=_Y_COLOR, lw=1.2, ls='--', alpha=0.6)
  # gz: vertical from floor to tip — shows z component
  gz, = ax.plot([vx, vx], [vy, vy], [0, vz], color=_Z_COLOR, lw=1.2, ls='--', alpha=0.6)
  ```
  Never draw a component guide along an axis itself — it becomes invisible against the axis line.
- Origin dot: `ax.scatter([0],[0],[0], color=TEXT_DIM, s=25, zorder=9)`
- Camera: `view_init(elev=25, azim=45)`
- Default camera for `_show_3d()`: `view_init(elev=20, azim=45)`
- **Always call `ax.disable_mouse_rotation()` immediately after creating a 3D axes.** Mouse drag rotation is disabled by default — enable it only when a figure is explicitly designed for free exploration.
- Never `plt.tight_layout()` on 3D figures
- Static title via `fig.text(0.5, TITLE_3D_Y, ..., **TITLE_3D_KW)`
- **Never use `set_xlabel` / `set_ylabel` / `set_zlabel`** — `set_zlabel` is silently clipped by matplotlib at `azim=45` and cannot be made reliable. Place labels manually with `ax.text()` as shown above. Stub out the default slots with `ax.set_zlabel('')` to suppress the empty label region.

---

## Slider Helper

Copy this into every notebook that uses interactive sliders:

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

---

## Widget Patterns

Figure, axes, and sliders are created **once at cell level** — never inside a function.
The draw function clears and redraws; `fig.canvas.draw_idle()` triggers the update.
`plt.show()` is called once at cell level after all callbacks are registered.

### 1-row widget

```python
_LIMIT = 6
view   = _LIMIT * 1.05   # always 1.05× — required for overlay anchor correctness

fig = plt.figure(figsize=GRAPH_FIGSIZE, facecolor=BACKGROUND)    # (8, 8.4)
configure_canvas(fig)
ax  = fig.add_axes(slider_rect(1))
sl_x = _make_slider(fig.add_axes([0.10, slider_y(0), 0.34, 0.030]), 'x', PALETTE[1], -6, 6, 3)
sl_y = _make_slider(fig.add_axes([0.56, slider_y(0), 0.34, 0.030]), 'y', PALETTE[2], -6, 6, 4)

def draw(val=None):
    ax.clear()
    style_ax(ax, xlim=(-view, view), ylim=(-view, view), tick_limit=_LIMIT)
    # ... draw content ...
    ax.set_title("Title", **TITLE_KW)
    fig.canvas.draw_idle()

sl_x.on_changed(draw); sl_y.on_changed(draw)
draw()
plt.show()
```

### 2-row widget

```python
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

### 3D widget

Use `slider_rect_3d(n_rows, has_title)` for the axes rect. Set up static 3D styling once;
use an `_artists` list to remove and redraw dynamic content. Always place the title with
`fig.text()` — `ax.set_title()` is unreliable on 3D axes.

```python
fig = plt.figure(figsize=GRAPH_FIGSIZE, facecolor=BACKGROUND)
configure_canvas(fig)
ax = fig.add_axes(slider_rect_3d(1, has_title=True), projection='3d')
ax.disable_mouse_rotation()
# ... one-time 3D setup (panes, grid, axis lines, labels, origin dot) ...
fig.text(0.5, TITLE_3D_Y, "3D title", **TITLE_3D_KW)
sl_x = _make_slider(fig.add_axes([0.10, slider_y(0), 0.34, 0.028]), 'x', PALETTE[0], -5, 5, 3)

_artists = []
def draw(val=None):
    for a in _artists:
        try: a.remove()
        except: pass
    _artists.clear()
    # ... create artists and append to _artists ...
    fig.canvas.draw_idle()

sl_x.on_changed(draw)
draw()
plt.show()
```
