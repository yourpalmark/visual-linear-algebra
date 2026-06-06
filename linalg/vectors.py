"""
Vectors — direction and magnitude. The first language of linear algebra.

Think of a vector like a wind gust: it has a direction it blows (angle)
and a strength (magnitude). Add two winds together and you get a new wind.
Scale one and it blows harder or softer, but always in the same direction.
"""

from __future__ import annotations

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from numpy.typing import NDArray
from . import style

ORIGIN: tuple[float, float] = (0.0, 0.0)


class Vector:
    """
    A 2D vector. Give it components, get back math and visuals.

    Examples
    --------
    v = Vector(3, 4)          # a vector pointing right 3, up 4
    u = Vector(-1, 2)
    v.magnitude()             # → 5.0
    v + u                     # → Vector(2, 6)
    v.dot(u)                  # → 5
    v.show()                  # opens a window with v drawn as an arrow
    v.show(u)                 # draw both vectors together
    """

    _data: NDArray[np.float64]

    def __init__(self, x: float, y: float) -> None:
        self.x = float(x)
        self.y = float(y)
        self._data = np.array([self.x, self.y], dtype=np.float64)

    # ── Arithmetic ──────────────────────────────────────────────────────────

    def __add__(self, other: Vector) -> Vector:
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other: Vector) -> Vector:
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, scalar: float) -> Vector:
        return Vector(self.x * scalar, self.y * scalar)

    def __rmul__(self, scalar: float) -> Vector:
        return self.__mul__(scalar)

    def __neg__(self) -> Vector:
        return Vector(-self.x, -self.y)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Vector):
            return NotImplemented
        return bool(np.isclose(self.x, other.x) and np.isclose(self.y, other.y))

    def __repr__(self) -> str:
        return f"Vector({self.x}, {self.y})"

    # ── Math ─────────────────────────────────────────────────────────────────

    def magnitude(self) -> float:
        """
        The length of the vector — how far it reaches.
        Pythagoras: sqrt(x² + y²). That's it.
        """
        return float(np.linalg.norm(self._data))

    def normalize(self) -> Vector:
        """
        Shrink (or stretch) the vector to exactly length 1.
        Same direction, pure direction — no strength left, just intent.
        Like a compass needle: tells you where, not how far.
        """
        mag = self.magnitude()
        if mag == 0:
            raise ValueError("Can't normalize the zero vector — it points nowhere.")
        return Vector(self.x / mag, self.y / mag)

    def dot(self, other: Vector) -> float:
        """
        The dot product — a single number that measures alignment.

        When two vectors point the same direction, dot product is large and positive.
        When they're perpendicular (90°), it's exactly zero — they share nothing.
        When they point opposite ways, it's negative.

        Geometrically: |a| × |b| × cos(angle between them).
        Think of it as: how much does 'other' go in the direction of 'self'?
        """
        return float(np.dot(self._data, other._data))

    def angle_to(self, other: Vector) -> float:
        """
        The angle between two vectors, in degrees.
        Uses the dot product relationship: cos(θ) = (a·b) / (|a||b|)
        """
        cos_theta = self.dot(other) / (self.magnitude() * other.magnitude())
        cos_theta = float(np.clip(cos_theta, -1.0, 1.0))
        return float(np.degrees(np.arccos(cos_theta)))

    def angle(self) -> float:
        """Angle this vector makes with the positive x-axis, in degrees."""
        return float(np.degrees(np.arctan2(self.y, self.x)))

    def scale(self, scalar: float) -> Vector:
        """Same as multiplication — stretch or shrink. Alias for clarity."""
        return self * scalar

    def project_onto(self, other: Vector) -> Vector:
        """
        Project this vector onto 'other'.
        Like shining a light perpendicular to 'other' — only the component
        that aligns with 'other' survives. The rest drops away.
        """
        other_norm = other.normalize()
        scalar = self.dot(other_norm)
        return other_norm * scalar

    # ── Visualization ────────────────────────────────────────────────────────

    def show(
        self,
        *others: Vector,
        labels: list[str] | None = None,
        title: str | None = None,
        fixed_limit: float | None = None,
    ) -> None:
        """
        Draw this vector — and optionally others — as arrows on a 2D plane.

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
        all_vectors = [self, *others]

        if fixed_limit is not None:
            # View extends slightly past the tick range so arrows at the edge aren't clipped
            view = fixed_limit * 1.05
            fig, ax = style.make_axes(
                xlim=(-view, view), ylim=(-view, view), tick_limit=fixed_limit
            )
            limit = view
        else:
            all_coords = [(v.x, v.y) for v in all_vectors]
            max_extent = max(max(abs(x), abs(y)) for x, y in all_coords)
            padding = max(max_extent * 0.4, 1.5)
            limit = max_extent + padding
            fig, ax = style.make_axes(xlim=(-limit, limit), ylim=(-limit, limit))

        default_labels = [f"v{i}" for i in range(len(all_vectors))]
        resolved_labels: list[str]
        if labels is None:
            resolved_labels = default_labels
        else:
            resolved_labels = list(labels) + default_labels[len(labels):]

        legend_patches = []

        for i, (vec, label) in enumerate(zip(all_vectors, resolved_labels)):
            color = style.PALETTE[i % len(style.PALETTE)]
            tail = ORIGIN
            head = (vec.x, vec.y)

            ax.annotate(
                "",
                xy=head,
                xytext=tail,
                arrowprops=dict(
                    arrowstyle="-|>",
                    color=color,
                    lw=2.2,
                    mutation_scale=18,
                ),
                zorder=4,
            )

            # Component lines — dashed lines showing x and y reach
            ax.plot([tail[0], head[0]], [tail[1], tail[1]], color=color, lw=1, linestyle="--", alpha=0.4, zorder=2)
            ax.plot([head[0], head[0]], [tail[1], head[1]], color=color, lw=1, linestyle="--", alpha=0.4, zorder=2)

            ax.scatter([head[0]], [head[1]], color=color, s=40, zorder=5)

            # Offset the label perpendicular to the arrow so it never sits on the line.
            # Use the CCW perpendicular; flip to CW if that would point downward.
            perp_dist = limit * 0.12
            mag_vec = vec.magnitude()
            if mag_vec > 1e-10:
                ux, uy = vec.x / mag_vec, vec.y / mag_vec
                px, py = -uy, ux          # CCW perpendicular
                if py < -0.1:             # pointing mostly downward — flip
                    px, py = uy, -ux
            else:
                px, py = 0.0, 1.0
            coord = f"({vec.x:g}, {vec.y:g})"
            ax.text(
                vec.x + px * perp_dist,
                vec.y + py * perp_dist,
                f"{label}\n{coord}",
                color=color,
                fontsize=10,
                fontfamily="monospace",
                ha="center",
                va="center",
                zorder=6,
                linespacing=1.6,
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
        first_color = style.PALETTE[0]
        arc_radius = limit * 0.15
        arc = mpatches.Arc(
            ORIGIN,
            arc_radius * 2,
            arc_radius * 2,
            angle=0,
            theta1=0,
            theta2=first_vec.angle(),
            color=first_color,
            lw=1.2,
            alpha=0.6,
        )
        ax.add_patch(arc)
        arc_mid_angle = np.radians(first_vec.angle() / 2)
        ax.text(
            arc_radius * 1.3 * np.cos(arc_mid_angle),
            arc_radius * 1.3 * np.sin(arc_mid_angle),
            f"{first_vec.angle():.1f}°",
            color=first_color,
            fontsize=8,
            alpha=0.7,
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

        plt.tight_layout()
        plt.show()

    def show_addition(self, other: Vector) -> None:
        """
        Visualize vector addition — the tip-to-tail method.

        Place the second vector at the tip of the first.
        The result (sum) is the straight line from origin to where you end up.
        Like walking: go 3 steps east, then 2 steps north — you end up at the sum.
        """
        result = self + other

        all_vecs = [self, other, result]
        max_extent = max(max(abs(v.x), abs(v.y)) for v in all_vecs)
        padding = max(max_extent * 0.4, 1.5)
        limit = max_extent + padding

        fig, ax = style.make_axes(xlim=(-limit, limit), ylim=(-limit, limit))

        color_a = style.PALETTE[0]
        color_b = style.PALETTE[1]
        color_r = style.PALETTE[2]

        def draw_arrow(start: tuple[float, float], end: tuple[float, float], color: str, lw: float = 2.2) -> None:
            ax.annotate(
                "",
                xy=end,
                xytext=start,
                arrowprops=dict(
                    arrowstyle="-|>",
                    color=color,
                    lw=lw,
                    mutation_scale=16,
                ),
                zorder=4,
            )

        draw_arrow(ORIGIN, (self.x, self.y), color_a)
        draw_arrow((self.x, self.y), (self.x + other.x, self.y + other.y), color_b)
        draw_arrow(ORIGIN, (result.x, result.y), color_r, lw=2.8)

        offset = limit * 0.035
        ax.text(self.x / 2 - offset * 2, self.y / 2 + offset, "a", color=color_a, fontsize=12, fontfamily="monospace")
        ax.text(self.x + other.x / 2 + offset, self.y + other.y / 2, "b", color=color_b, fontsize=12, fontfamily="monospace")
        ax.text(result.x + offset, result.y + offset, "a + b", color=color_r, fontsize=12, fontfamily="monospace")

        patches = [
            mpatches.Patch(color=color_a, label=f"a = ({self.x:+.2f}, {self.y:+.2f})"),
            mpatches.Patch(color=color_b, label=f"b = ({other.x:+.2f}, {other.y:+.2f})"),
            mpatches.Patch(color=color_r, label=f"a + b = ({result.x:+.2f}, {result.y:+.2f})"),
        ]
        ax.legend(
            handles=patches,
            loc="upper left",
            framealpha=0.15,
            facecolor=style.BACKGROUND,
            edgecolor=style.AXIS,
            labelcolor=style.TEXT,
            fontsize=9,
            prop={"family": "monospace"},
        )

        ax.set_title("Vector Addition — tip to tail", color=style.TEXT, fontsize=13, pad=12, fontfamily="monospace")
        plt.tight_layout()
        plt.show()

    def show_dot_product(self, other: Vector) -> None:
        """
        Visualize the dot product — how much two vectors agree.

        Shows both vectors, the projection of self onto other,
        and highlights the angle between them.
        """
        projection = self.project_onto(other)
        result_dot = self.dot(other)
        angle_deg = self.angle_to(other)

        all_vecs = [self, other, projection]
        max_extent = max(max(abs(v.x), abs(v.y)) for v in all_vecs if v.magnitude() > 0)
        padding = max(max_extent * 0.4, 1.5)
        limit = max_extent + padding

        fig, ax = style.make_axes(xlim=(-limit, limit), ylim=(-limit, limit))

        color_a = style.PALETTE[0]
        color_b = style.PALETTE[1]
        color_p = style.PALETTE[4]

        def draw_arrow(start: tuple[float, float], end: tuple[float, float], color: str, lw: float = 2.2) -> None:
            ax.annotate(
                "",
                xy=end,
                xytext=start,
                arrowprops=dict(
                    arrowstyle="-|>",
                    color=color,
                    lw=lw,
                    mutation_scale=16,
                ),
                zorder=4,
            )

        draw_arrow(ORIGIN, (self.x, self.y), color_a)
        draw_arrow(ORIGIN, (other.x, other.y), color_b)

        if projection.magnitude() > 1e-10:
            draw_arrow(ORIGIN, (projection.x, projection.y), color_p, lw=2.8)
            ax.plot(
                [self.x, projection.x],
                [self.y, projection.y],
                color=color_p, lw=1.0, linestyle="--", alpha=0.5, zorder=2,
            )

        arc_r = limit * 0.18
        arc = mpatches.Arc(
            ORIGIN, arc_r * 2, arc_r * 2,
            angle=0,
            theta1=min(self.angle(), other.angle()),
            theta2=max(self.angle(), other.angle()),
            color=style.TEXT_DIM, lw=1.0,
        )
        ax.add_patch(arc)
        mid_angle = np.radians((self.angle() + other.angle()) / 2)
        ax.text(
            arc_r * 1.4 * np.cos(mid_angle),
            arc_r * 1.4 * np.sin(mid_angle),
            f"{angle_deg:.1f}°",
            color=style.TEXT_DIM, fontsize=8, ha="center", va="center", fontfamily="monospace",
        )

        offset = limit * 0.035
        ax.text(self.x + offset, self.y + offset, "a", color=color_a, fontsize=12, fontfamily="monospace")
        ax.text(other.x + offset, other.y + offset, "b", color=color_b, fontsize=12, fontfamily="monospace")
        if projection.magnitude() > 1e-10:
            ax.text(projection.x / 2, projection.y / 2 - offset * 2, "proj", color=color_p, fontsize=9, fontfamily="monospace")

        patches = [
            mpatches.Patch(color=color_a, label=f"a = ({self.x:+.2f}, {self.y:+.2f})"),
            mpatches.Patch(color=color_b, label=f"b = ({other.x:+.2f}, {other.y:+.2f})"),
            mpatches.Patch(color=color_p, label=f"proj of a onto b = ({projection.x:+.2f}, {projection.y:+.2f})"),
            mpatches.Patch(color=style.TEXT_DIM, label=f"a · b = {result_dot:.3f}   angle = {angle_deg:.1f}°"),
        ]
        ax.legend(
            handles=patches,
            loc="upper left",
            framealpha=0.15,
            facecolor=style.BACKGROUND,
            edgecolor=style.AXIS,
            labelcolor=style.TEXT,
            fontsize=9,
            prop={"family": "monospace"},
        )

        ax.set_title("Dot Product — measuring alignment", color=style.TEXT, fontsize=13, pad=12, fontfamily="monospace")
        plt.tight_layout()
        plt.show()
