"""
Vectors - direction and magnitude. The first language of linear algebra.

A vector is like a wind gust: it has a direction (which way it blows) and a
strength (magnitude). You can add winds, scale them, and measure how much they
agree with each other. That intuition works in 2D, 3D, and any number of
dimensions - the same formulas, just more components.
"""

from __future__ import annotations

import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import mpl_toolkits.mplot3d  # noqa: F401 - registers the '3d' projection
import numpy as np
from numpy.typing import NDArray

from . import style


class Vector:
    """
    A vector of any dimension. Give it components, get back math and visuals.

    Examples
    --------
    v = Vector(3, 4)           # 2D
    u = Vector(1, 2, 3)        # 3D
    w = Vector(1, 0, 0, 1, 0)  # 5D - the kind used in ML embeddings

    v.magnitude()              # → 5.0
    v.normalize()              # → Vector(0.6, 0.8)
    v.dot(Vector(1, 0))        # → 3.0
    u.cross(Vector(0, 1, 0))   # → Vector(0, 0, 1)  (3D only)
    v.show()                   # draw as an arrow   (2D only)
    """

    _data: NDArray[np.float64]

    def __init__(self, *components: float) -> None:
        if len(components) == 0:
            raise ValueError("A vector must have at least one component.")
        self._data = np.array(components, dtype=np.float64)

    # ── Properties ───────────────────────────────────────────────────────────

    @property
    def x(self) -> float:
        """First component. Always available."""
        return float(self._data[0])

    @property
    def y(self) -> float:
        """Second component. Available for dim ≥ 2."""
        if self.dim < 2:
            raise AttributeError(
                f"This is a {self.dim}D vector; it has no y component."
            )
        return float(self._data[1])

    @property
    def z(self) -> float:
        """Third component. Available for dim ≥ 3."""
        if self.dim < 3:
            raise AttributeError(
                f"This is a {self.dim}D vector; it has no z component."
            )
        return float(self._data[2])

    @property
    def components(self) -> NDArray[np.float64]:
        """All components as a NumPy array. Returns a copy."""
        return self._data.copy()

    @property
    def dim(self) -> int:
        """Number of dimensions."""
        return len(self._data)

    def __getitem__(self, index: int) -> float:
        return float(self._data[index])

    def __len__(self) -> int:
        return self.dim

    # ── Arithmetic ───────────────────────────────────────────────────────────

    def _check_dims(self, other: Vector) -> None:
        if self.dim != other.dim:
            raise ValueError(
                f"Both vectors must have the same dimension: "
                f"got {self.dim}D and {other.dim}D."
            )

    def __add__(self, other: Vector) -> Vector:
        self._check_dims(other)
        return Vector(*(self._data + other._data))

    def __sub__(self, other: Vector) -> Vector:
        self._check_dims(other)
        return Vector(*(self._data - other._data))

    def __mul__(self, scalar: float) -> Vector:
        return Vector(*(self._data * scalar))

    def __rmul__(self, scalar: float) -> Vector:
        return self.__mul__(scalar)

    def __neg__(self) -> Vector:
        return Vector(*(-self._data))

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Vector):
            return NotImplemented
        if self.dim != other.dim:
            return False
        return bool(np.allclose(self._data, other._data))

    def __repr__(self) -> str:
        coords = ", ".join(f"{c:g}" for c in self._data)
        return f"Vector({coords})"

    # ── Math ─────────────────────────────────────────────────────────────────

    def magnitude(self) -> float:
        """
        The length of the vector - how far it reaches.
        Pythagoras generalized: sqrt(x₁² + x₂² + ... + xₙ²). Works in any dimension.
        """
        return float(np.linalg.norm(self._data))

    def normalize(self) -> Vector:
        """
        Shrink (or stretch) the vector to exactly length 1.
        Same direction, pure direction - no strength left, just intent.
        Like a compass needle: tells you where, not how far. Works in any dimension.
        """
        mag = self.magnitude()
        if mag == 0:
            raise ValueError("Can't normalize the zero vector; it points nowhere.")
        return Vector(*(self._data / mag))

    def dot(self, other: Vector) -> float:
        """
        The dot product - a single number that measures alignment.

        Same direction → large positive. Perpendicular → zero. Opposite → negative.
        Geometrically: |a| × |b| × cos(θ). Works in any number of dimensions,
        which is what makes it so useful in ML and data science.
        """
        self._check_dims(other)
        return float(np.dot(self._data, other._data))

    def cross(self, other: Vector) -> Vector:
        """
        The cross product - a vector perpendicular to both inputs. 3D only.

        Its magnitude is the area of the parallelogram formed by the two vectors.
        Its direction follows the right-hand rule: curl your fingers from self toward
        other, and your thumb points along the result.

        There is no equivalent operation in dimensions other than 3 (and 7, in pure math).
        """
        if self.dim != 3 or other.dim != 3:
            raise ValueError(
                f"cross() requires 3D vectors. Got {self.dim}D and {other.dim}D."
            )
        return Vector(*np.cross(self._data, other._data))

    def angle_to(self, other: Vector) -> float:
        """
        The angle between two vectors, in degrees. Works in any dimension.
        Uses the dot product: cos(θ) = (a · b) / (|a| |b|).
        """
        self._check_dims(other)
        cos_theta = self.dot(other) / (self.magnitude() * other.magnitude())
        return float(np.degrees(np.arccos(np.clip(cos_theta, -1.0, 1.0))))

    def angle(self) -> float:
        """
        Angle this vector makes with the positive x-axis, in degrees. 2D only.
        For the angle between any two vectors (any dimension), use angle_to().
        """
        if self.dim != 2:
            raise ValueError(
                "angle() measures the angle with the x-axis; only defined for 2D vectors. "
                "Use angle_to() to measure the angle between any two vectors."
            )
        return float(np.degrees(np.arctan2(self.y, self.x)))

    def scale(self, scalar: float) -> Vector:
        """Stretch or shrink the vector. Alias for multiplication, for clarity."""
        return self * scalar

    def project_onto(self, other: Vector) -> Vector:
        """
        Project this vector onto 'other'. Works in any dimension.
        Like shining a light perpendicular to 'other': only the component
        that aligns with 'other' survives. The rest drops away.
        """
        self._check_dims(other)
        other_norm = other.normalize()
        return other_norm * self.dot(other_norm)

    # ── Visualization ─────────────────────────────────────────────────────────

    def _require_2d(self, method: str) -> None:
        if self.dim != 2:
            raise NotImplementedError(
                f"{method} supports 2D vectors only. "
                f"3D visualization is introduced in lesson 02."
            )

    def _show_3d(
        self,
        *others: Vector,
        labels: list[str] | None = None,
        title: str | None = None,
    ) -> None:
        """Draw 3D vectors as arrows. Called by show() when dim == 3."""
        for v in others:
            if v.dim != 3:
                raise ValueError(
                    f"All vectors must be 3D when show() is called on a 3D vector. "
                    f"Got a {v.dim}D vector."
                )

        all_vectors = [self, *others]

        max_extent = max(max(abs(float(c)) for c in v.components) for v in all_vectors)
        limit = max(max_extent * 1.25, 2.0)

        default_labels = [f"v{i}" for i in range(len(all_vectors))]
        resolved_labels: list[str] = (
            list(labels) + default_labels[len(labels) :]
            if labels is not None
            else default_labels
        )

        fig = plt.figure(figsize=(8, 8), facecolor=style.BACKGROUND)
        style.configure_canvas(fig)
        ax = fig.add_subplot(111, projection="3d")
        ax.set_position([0.05, 0.05, 0.90, 0.90])
        ax.disable_mouse_rotation()
        ax.set_facecolor(style.BACKGROUND)
        fig.patch.set_facecolor(style.BACKGROUND)

        for pane in [ax.xaxis.pane, ax.yaxis.pane, ax.zaxis.pane]:
            pane.fill = False
            pane.set_edgecolor(style.GRID)

        ax.grid(True, color=style.GRID, linewidth=0.6, linestyle="-")
        ax.tick_params(colors=style.TEXT_DIM, labelsize=8)
        ax.set_xlabel("")
        ax.set_ylabel("")
        ax.set_zlabel("")

        ax.set_xlim(-limit, limit)
        ax.set_ylim(-limit, limit)
        ax.set_zlim(-limit, limit)
        ax.view_init(elev=20, azim=45)

        # Dashed axis lines through origin with labels at their positive tips
        lbl = limit * 1.08
        for xs, ys, zs in [
            ([-limit, limit], [0, 0], [0, 0]),
            ([0, 0], [-limit, limit], [0, 0]),
            ([0, 0], [0, 0], [-limit, limit]),
        ]:
            ax.plot(
                xs, ys, zs, color=style.TEXT, linewidth=1.2, linestyle="-", zorder=1
            )
        ax.text(
            lbl,
            0,
            0,
            "x",
            color=style.TEXT,
            fontsize=11,
            fontfamily="monospace",
            ha="center",
            va="center",
        )
        ax.text(
            0,
            lbl,
            0,
            "y",
            color=style.TEXT,
            fontsize=11,
            fontfamily="monospace",
            ha="center",
            va="center",
        )
        ax.text(
            0,
            0,
            lbl,
            "z",
            color=style.TEXT,
            fontsize=11,
            fontfamily="monospace",
            ha="center",
            va="center",
        )
        ax.scatter([0], [0], [0], color=style.TEXT_DIM, s=25, zorder=9)

        legend_patches = []

        for i, (vec, label) in enumerate(
            zip(all_vectors, resolved_labels, strict=True)
        ):
            color = style.PALETTE[i % len(style.PALETTE)]

            ax.quiver(
                0,
                0,
                0,
                vec.x,
                vec.y,
                vec.z,
                color=color,
                arrow_length_ratio=0.12,
                linewidth=2.2,
            )

            ax.plot(
                [0, vec.x], [0, vec.y], [0, 0], color=color, lw=1.2, ls="--", alpha=0.6
            )
            ax.plot(
                [vec.x, vec.x],
                [vec.y, vec.y],
                [0, vec.z],
                color=color,
                lw=1.2,
                ls="--",
                alpha=0.6,
            )

            push = 0.12
            ax.text(
                vec.x * (1 + push),
                vec.y * (1 + push),
                vec.z * (1 + push),
                f"{label}  ({vec.x:g}, {vec.y:g}, {vec.z:g})",
                color=color,
                fontsize=9,
                fontfamily="monospace",
            )

            legend_patches.append(
                mpatches.Patch(
                    color=color,
                    label=(
                        f"{label}  ({vec.x:+.2f}, {vec.y:+.2f}, {vec.z:+.2f})"
                        f"   |{label}| = {vec.magnitude():.3f}"
                    ),
                )
            )

        ax.legend(
            handles=legend_patches,
            loc="upper left",
            framealpha=0.15,
            facecolor=style.BACKGROUND,
            edgecolor=style.AXIS,
            labelcolor=style.TEXT,
            fontsize=9,
            prop={"family": "monospace"},
        )

        ax.set_title(
            title or "Vectors (3D)",
            color=style.TEXT,
            fontsize=13,
            pad=12,
            fontfamily="monospace",
        )

        plt.show()

    def show(
        self,
        *others: Vector,
        labels: list[str] | None = None,
        title: str | None = None,
        fixed_limit: float | None = None,
    ) -> None:
        """
        Draw this vector (and optionally others) as arrows on a 2D plane.

        Parameters
        ----------
        *others : Vector
            Additional vectors to draw alongside this one.
        labels : list[str] | None
            Names for each vector. First label is for self, then others in order.
        title : str | None
            A title for the plot.
        fixed_limit : float | None
            Pin the view to ±fixed_limit on both axes. Pass this from interactive
            widgets so the grid never changes as the slider moves.
        """
        if self.dim == 3:
            self._show_3d(*others, labels=labels, title=title)
            return
        if self.dim != 2:
            raise NotImplementedError(
                f"show() supports 2D and 3D vectors only. This is a {self.dim}D vector."
            )
        for v in others:
            if v.dim != 2:
                raise NotImplementedError(
                    f"All vectors must be 2D in a 2D plot. Got a {v.dim}D vector."
                )

        all_vectors = [self, *others]
        origin = (0.0, 0.0)

        if fixed_limit is not None:
            view = fixed_limit * 1.05
            _fig, ax = style.make_axes(
                xlim=(-view, view), ylim=(-view, view), tick_limit=fixed_limit
            )
            limit = view
        else:
            all_coords = [(v.x, v.y) for v in all_vectors]
            max_extent = max(max(abs(x), abs(y)) for x, y in all_coords)
            padding = max(max_extent * 0.4, 1.5)
            limit = max_extent + padding
            _fig, ax = style.make_axes(xlim=(-limit, limit), ylim=(-limit, limit))

        default_labels = [f"v{i}" for i in range(len(all_vectors))]
        resolved_labels: list[str]
        if labels is None:
            resolved_labels = default_labels
        else:
            resolved_labels = list(labels) + default_labels[len(labels) :]

        legend_patches = []

        for i, (vec, label) in enumerate(
            zip(all_vectors, resolved_labels, strict=True)
        ):
            color = style.PALETTE[i % len(style.PALETTE)]
            head = (vec.x, vec.y)

            ax.annotate(
                "",
                xy=head,
                xytext=origin,
                arrowprops={
                    "arrowstyle": "-|>",
                    "color": color,
                    "lw": 2.2,
                    "mutation_scale": 18,
                },
                zorder=4,
                annotation_clip=False,
            )

            ax.plot(
                [origin[0], head[0]],
                [origin[1], origin[1]],
                color=style.PALETTE[1],
                lw=1.2,
                linestyle="--",
                alpha=0.65,
                zorder=2,
            )
            ax.plot(
                [head[0], head[0]],
                [origin[1], head[1]],
                color=style.PALETTE[2],
                lw=1.2,
                linestyle="--",
                alpha=0.65,
                zorder=2,
            )
            ax.scatter([head[0]], [head[1]], color=color, s=40, zorder=8)

            style.label_near_tip(
                ax,
                vec.x,
                vec.y,
                f"{label}\n({vec.x:g}, {vec.y:g})",
                limit=limit,
                color=color,
            )

            mag = vec.magnitude()
            ang = vec.angle()
            legend_patches.append(
                mpatches.Patch(
                    color=color,
                    label=f"{label}  ({vec.x:+.2f}, {vec.y:+.2f})   |{label}| = {mag:.3f}   θ = {ang:.1f}°",
                )
            )

        first_vec = all_vectors[0]
        arc_radius = limit * 0.15
        arc = mpatches.Arc(
            origin,
            arc_radius * 2,
            arc_radius * 2,
            angle=0,
            theta1=0,
            theta2=first_vec.angle(),
            color=style.PALETTE[3],
            lw=1.2,
            alpha=0.6,
        )
        ax.add_patch(arc)
        arc_mid_angle = np.radians(first_vec.angle() / 2)
        ax.text(
            arc_radius * 1.3 * np.cos(arc_mid_angle),
            arc_radius * 1.3 * np.sin(arc_mid_angle),
            f"{first_vec.angle():.1f}°",
            color=style.PALETTE[3],
            fontsize=8,
            ha="center",
            va="center",
            fontfamily="monospace",
        )

        ax.legend(
            handles=legend_patches,
            loc="upper left",
            framealpha=0.15,
            facecolor=style.BACKGROUND,
            edgecolor=style.AXIS,
            labelcolor=style.TEXT,
            fontsize=9,
            prop={"family": "monospace"},
        )

        ax.set_title(
            title or "Vectors",
            color=style.TEXT,
            fontsize=13,
            pad=12,
            fontfamily="monospace",
        )

        plt.show()

    def show_addition(self, other: Vector) -> None:
        """
        Visualize vector addition - the tip-to-tail method. 2D only.

        Place the second vector at the tip of the first. The result is the straight
        line from origin to where you end up. Like walking: go east, then north;
        the sum is the shortcut that gets you there directly.
        """
        self._require_2d("show_addition()")
        other._require_2d("show_addition()")

        result = self + other
        all_vecs = [self, other, result]
        max_extent = max(max(abs(v.x), abs(v.y)) for v in all_vecs)
        padding = max(max_extent * 0.4, 1.5)
        limit = max_extent + padding

        _fig, ax = style.make_axes(xlim=(-limit, limit), ylim=(-limit, limit))

        color_a = style.PALETTE[0]
        color_b = style.PALETTE[1]
        color_r = style.PALETTE[2]
        origin = (0.0, 0.0)

        def draw_arrow(
            start: tuple[float, float],
            end: tuple[float, float],
            color: str,
            lw: float = 2.2,
        ) -> None:
            ax.annotate(
                "",
                xy=end,
                xytext=start,
                arrowprops={
                    "arrowstyle": "-|>",
                    "color": color,
                    "lw": lw,
                    "mutation_scale": 16,
                },
                zorder=4,
                annotation_clip=False,
            )

        draw_arrow(origin, (self.x, self.y), color_a)
        draw_arrow((self.x, self.y), (self.x + other.x, self.y + other.y), color_b)
        draw_arrow(origin, (result.x, result.y), color_r, lw=2.8)

        offset = limit * 0.035
        ax.text(
            self.x / 2 - offset * 2,
            self.y / 2 + offset,
            "a",
            color=color_a,
            fontsize=12,
            fontfamily="monospace",
        )
        ax.text(
            self.x + other.x / 2 + offset,
            self.y + other.y / 2,
            "b",
            color=color_b,
            fontsize=12,
            fontfamily="monospace",
        )
        ax.text(
            result.x + offset,
            result.y + offset,
            "a + b",
            color=color_r,
            fontsize=12,
            fontfamily="monospace",
        )

        ax.legend(
            handles=[
                mpatches.Patch(
                    color=color_a, label=f"a = ({self.x:+.2f}, {self.y:+.2f})"
                ),
                mpatches.Patch(
                    color=color_b, label=f"b = ({other.x:+.2f}, {other.y:+.2f})"
                ),
                mpatches.Patch(
                    color=color_r, label=f"a + b = ({result.x:+.2f}, {result.y:+.2f})"
                ),
            ],
            loc="upper left",
            framealpha=0.15,
            facecolor=style.BACKGROUND,
            edgecolor=style.AXIS,
            labelcolor=style.TEXT,
            fontsize=9,
            prop={"family": "monospace"},
        )

        ax.set_title(
            "Vector Addition: tip to tail",
            color=style.TEXT,
            fontsize=13,
            pad=12,
            fontfamily="monospace",
        )
        plt.show()

    def show_dot_product(self, other: Vector) -> None:
        """
        Visualize the dot product - how much two vectors agree. 2D only.

        Shows both vectors, the projection of self onto other,
        and highlights the angle between them.
        """
        self._require_2d("show_dot_product()")
        other._require_2d("show_dot_product()")

        projection = self.project_onto(other)
        result_dot = self.dot(other)
        angle_deg = self.angle_to(other)

        all_vecs = [self, other, projection]
        max_extent = max(max(abs(v.x), abs(v.y)) for v in all_vecs if v.magnitude() > 0)
        padding = max(max_extent * 0.4, 1.5)
        limit = max_extent + padding

        _fig, ax = style.make_axes(xlim=(-limit, limit), ylim=(-limit, limit))

        color_a = style.PALETTE[0]
        color_b = style.PALETTE[1]
        color_p = style.PALETTE[4]
        origin = (0.0, 0.0)

        def draw_arrow(
            start: tuple[float, float],
            end: tuple[float, float],
            color: str,
            lw: float = 2.2,
        ) -> None:
            ax.annotate(
                "",
                xy=end,
                xytext=start,
                arrowprops={
                    "arrowstyle": "-|>",
                    "color": color,
                    "lw": lw,
                    "mutation_scale": 16,
                },
                zorder=4,
                annotation_clip=False,
            )

        draw_arrow(origin, (self.x, self.y), color_a)
        draw_arrow(origin, (other.x, other.y), color_b)

        if projection.magnitude() > 1e-10:
            draw_arrow(origin, (projection.x, projection.y), color_p, lw=2.8)
            ax.plot(
                [self.x, projection.x],
                [self.y, projection.y],
                color=color_p,
                lw=1.0,
                linestyle="--",
                alpha=0.5,
                zorder=2,
            )

        arc_r = limit * 0.18
        ax.add_patch(
            mpatches.Arc(
                origin,
                arc_r * 2,
                arc_r * 2,
                angle=0,
                theta1=min(self.angle(), other.angle()),
                theta2=max(self.angle(), other.angle()),
                color=style.TEXT_DIM,
                lw=1.0,
            )
        )
        mid_angle = np.radians((self.angle() + other.angle()) / 2)
        ax.text(
            arc_r * 1.4 * np.cos(mid_angle),
            arc_r * 1.4 * np.sin(mid_angle),
            f"{angle_deg:.1f}°",
            color=style.TEXT_DIM,
            fontsize=8,
            ha="center",
            va="center",
            fontfamily="monospace",
        )

        offset = limit * 0.035
        ax.text(
            self.x + offset,
            self.y + offset,
            "a",
            color=color_a,
            fontsize=12,
            fontfamily="monospace",
        )
        ax.text(
            other.x + offset,
            other.y + offset,
            "b",
            color=color_b,
            fontsize=12,
            fontfamily="monospace",
        )
        if projection.magnitude() > 1e-10:
            ax.text(
                projection.x / 2,
                projection.y / 2 - offset * 2,
                "proj",
                color=color_p,
                fontsize=9,
                fontfamily="monospace",
            )

        ax.legend(
            handles=[
                mpatches.Patch(
                    color=color_a, label=f"a = ({self.x:+.2f}, {self.y:+.2f})"
                ),
                mpatches.Patch(
                    color=color_b, label=f"b = ({other.x:+.2f}, {other.y:+.2f})"
                ),
                mpatches.Patch(
                    color=color_p,
                    label=f"proj of a onto b = ({projection.x:+.2f}, {projection.y:+.2f})",
                ),
                mpatches.Patch(
                    color=style.TEXT_DIM,
                    label=f"a · b = {result_dot:.3f}   angle = {angle_deg:.1f}°",
                ),
            ],
            loc="upper left",
            framealpha=0.15,
            facecolor=style.BACKGROUND,
            edgecolor=style.AXIS,
            labelcolor=style.TEXT,
            fontsize=9,
            prop={"family": "monospace"},
        )

        ax.set_title(
            "Dot Product: measuring alignment",
            color=style.TEXT,
            fontsize=13,
            pad=12,
            fontfamily="monospace",
        )
        plt.show()
