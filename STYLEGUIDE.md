# Visual Styleguide — math-linear-algebra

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
| `GRID` | `#1e2830` | Grid lines |

### Palette roles — strict, never reassigned

| Constant | Hex | Role |
|---|---|---|
| `PALETTE[0]` | `#f0b844` | Gold — primary vectors (v, a, sv, the "subject" vector) |
| `PALETTE[1]` | `#5fc4a0` | Seafoam — x component, x slider label, vector b |
| `PALETTE[2]` | `#e07b5a` | Terracotta — y component, y slider, a+b result, a−b result |
| `PALETTE[3]` | `#8bb4e8` | Sky blue — angle θ arc, standalone θ slider |
| `PALETTE[4]` | `#c78cd4` | Violet — unit vector v̂, projection shadow, b−a result |
| `PALETTE[5]` | `#e8c87a` | Warm sand — reserved / b−a path intermediate |

### Slider and overlay chrome

| Constant | Hex | Used for |
|---|---|---|
| `TRACK` / `_TRACK` | `#2a3540` | Slider track background |
| `BORDER` / `_BORDER` | `#3a4d5a` | Slider border, overlay box border |
| `_ACTIVE_BG` | `#2a3540` | Active toggle button background |
| `_INACTIVE_BG` | `#1a2228` | Inactive toggle button background |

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
| 3D axis lines | `1.2` | `solid` | x/y/z axis through origin |
| 3D component shadows | `1.2` | `dashed`, `alpha=0.6` | Floor/wall projection guides |

Component guide lines always: `lw=1.2, ls='--', alpha=0.65`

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

### Toggle buttons / checkboxes (overlaid on graph)

Anything that shows/hides a graph element or switches a view mode goes **on top of the graph** as an overlay, never below as an external widget.

- Position: lower-left of the graph area, **above** any info overlay box
- Gap from info box top: `0.008` figure fraction
- Background: the axes facecolor serves as the overlay background (no separate Rectangle needed)
- Border: `edgecolor='#3a4d5a', linewidth=0.8`
- **Height: `0.026`** figure fraction — tight padding around 9pt text
- **Width per button: `0.115`** figure fraction — fits 8-char label with ~3mm side padding
- Gap between buttons: `0.004` figure fraction
- Two buttons side-by-side: A at `[0.08, y, 0.115, 0.026]`, B at `[0.199, y, 0.115, 0.026]`

**Never use ipywidgets (w.ToggleButtons, w.Checkbox, etc.) for graph controls.** All controls that interact with matplotlib figures must be matplotlib widgets so they can be positioned inside the figure.

---

## Overlay Boxes (info text on graph)

Any text drawn inside the axes that needs to remain readable against arbitrary graph content gets a dark background box.

### For floating text overlays (e.g. scaling equation, dot product formula)

```python
ax.add_patch(plt.Rectangle((bx, by), box_w, box_h,
    facecolor='#1a2228', edgecolor='#3a4d5a',
    alpha=0.92, zorder=5, linewidth=0.8))
ax.text(bx + pad, text_y, 'label',
    color=TEXT, fontsize=9, fontfamily='monospace',
    va='center', zorder=6, clip_on=True)
```

- `facecolor='#1a2228'`, `edgecolor='#3a4d5a'`, `alpha=0.92`, `linewidth=0.8`
- Box anchored to grid bottom-left: `(bx, by) = (-LIMIT, -LIMIT)`
- `zorder=5` for box, `zorder=6` for text
- Always `clip_on=True` on text to prevent axes expansion

### Sizing overlay boxes

Character width and row height scale with the widget's data range. Calibrate from the direction widget at `_SLIDER_LIMIT=6`:

```python
# Scale these constants proportionally: new_cw = 0.115 * (data_range / 12.6)
_OVL_CW  = 0.115   # char width in data units at ±6 view
_OVL_RH  = 0.30    # row height
_OVL_PAD = 0.18    # padding

box_w = n_chars * _OVL_CW + 2 * _OVL_PAD
box_h = n_rows  * _OVL_RH + 2 * _OVL_PAD
```

For widgets with bounded data ranges (e.g. dot product ±3.45), use a **fixed box width** to avoid autoscaling issues, or set `ax.autoscale(False)` immediately after `style_ax` and re-lock limits at the end of the draw function. Always call `ax.autoscale(False)` after `style_ax` and re-lock limits at the end of the draw function.

---

## Checkbox / RadioButtons Styling

```python
cb_ax.set_facecolor(BACKGROUND)
for sp in cb_ax.spines.values():
    sp.set_edgecolor('#3a4d5a')
    sp.set_linewidth(0.8)
# For mwidgets.CheckButtons:
cb.set_frame_props({'edgecolors': '#3a4d5a', 'facecolors': BACKGROUND})
cb.set_check_props({'facecolors': active_color})
for lbl in cb.labels:
    lbl.set_fontfamily('monospace')
    lbl.set_fontsize(9)
    lbl.set_color(label_color)
```

---

## Toggle Button Pair Styling (mwidgets.Button)

```python
_TRACK  = '#2a3540'
_BORDER = '#3a4d5a'
_ACTIVE_BG   = '#2a3540'
_INACTIVE_BG = '#1a2228'

btn_ax = fig.add_axes([left, y, width, height])
btn_ax.set_facecolor(_ACTIVE_BG)   # or _INACTIVE_BG for inactive
for sp in btn_ax.spines.values():
    sp.set_edgecolor(_BORDER)
    sp.set_linewidth(0.8)

btn = mwidgets.Button(btn_ax, 'label',
    color=_ACTIVE_BG,    # background when not hovered
    hovercolor=_TRACK)   # background when hovered
btn.label.set_fontfamily('monospace')
btn.label.set_fontsize(9)
btn.label.set_color(TEXT)     # active: TEXT, inactive: TEXT_DIM
```

State management: maintain a single mutable list `_state = ['option_a']`. In the draw function, call `_update_btn_style()` first to sync button appearance with state.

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

## Segment Labels (`seg_label`)

```python
seg_label(ax, x0, y0, x1, y1, text, color, side=±1, pad_fraction=0.05)
```

- Returns the `Text` artist — capture it if using artist-list pattern
- `side=+1` → label to the left of travel direction
- `side=-1` → label to the right
- Alternate sides when two vectors share a path to avoid stacking
- `pad_fraction=0.05` is standard; increase to `0.08` for crowded areas

---

## 3D Widgets

### Axis colors — follow the 3D industry standard (RGB = XYZ)

| Axis | Hex | Name |
|---|---|---|
| x | `#d45050` | Muted red |
| y | `#50b070` | Muted green |
| z | `#5070d4` | Muted blue |

Use these for axis lines **and** their labels. This matches the convention used in Blender, Unity, three.js, and most 3D tools — students who have seen any 3D software will already know it. Apply these wherever possible; fall back to `TEXT` only when a specific axis color would be confusing in context.

```python
_X_COLOR = '#d45050'
_Y_COLOR = '#50b070'
_Z_COLOR = '#5070d4'

for xs, ys, zs, color in [
    ([-limit, limit], [0, 0], [0, 0], _X_COLOR),
    ([0, 0], [-limit, limit], [0, 0], _Y_COLOR),
    ([0, 0], [0, 0], [-limit, limit], _Z_COLOR),
]:
    ax.plot(xs, ys, zs, color=color, lw=1.2, ls='-', zorder=1)
lbl = limit * 1.08
ax.text(lbl, 0,   0,   'x', color=_X_COLOR, fontsize=11, fontfamily='monospace', ha='center', va='center')
ax.text(0,   lbl, 0,   'y', color=_Y_COLOR, fontsize=11, fontfamily='monospace', ha='center', va='center')
ax.text(0,   0,   lbl, 'z', color=_Z_COLOR, fontsize=11, fontfamily='monospace', ha='center', va='center')
```

- **Component guide lines match axis colors** — x → `_X_COLOR` (#d45050), y → `_Y_COLOR` (#50b070), z → `_Z_COLOR` (#5070d4). Never use the vector color or a generic color for component guides. This also applies to 2D: x guide → `PALETTE[1]` (seafoam), y guide → `PALETTE[2]` (terracotta).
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
