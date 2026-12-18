"""
Tests for the drawing methods on Vector (show, show_addition, show_dot_product).

Each test runs the method headless (see conftest.py) and reads the finished
figure back: where the arrow tips landed, what the legend says, what the title
is. If these hold, the picture says what the math says.
"""

import matplotlib.pyplot as plt
import pytest
from matplotlib.axes import Axes
from matplotlib.colors import to_rgb
from matplotlib.patches import FancyArrowPatch
from matplotlib.text import Annotation
from mpl_toolkits.mplot3d import Axes3D

from linalg import Vector, style


def current_axes() -> Axes:
    return plt.gcf().axes[0]


def arrows(ax: Axes) -> list[Annotation]:
    """The arrow annotations on an axes (annotate('') draws the arrow, no text)."""
    return [t for t in ax.texts if isinstance(t, Annotation)]


def arrow_shape(arrow: Annotation) -> FancyArrowPatch:
    """The drawn arrow itself (its colour and weight), which annotate() may leave unset."""
    assert arrow.arrow_patch is not None
    return arrow.arrow_patch


def captions(ax: Axes) -> list[str]:
    """The plain text labels on an axes, arrows excluded."""
    return [t.get_text() for t in ax.texts if not isinstance(t, Annotation)]


def legend_lines(ax: Axes) -> list[str]:
    legend = ax.get_legend()
    assert legend is not None
    return [t.get_text() for t in legend.get_texts()]


class TestScale:
    def test_scale_matches_multiplication(self) -> None:
        v = Vector(1, -2, 3)
        assert v.scale(2.5) == v * 2.5 == 2.5 * v

    def test_scale_by_zero_collapses_to_the_origin(self) -> None:
        assert Vector(4, 5).scale(0) == Vector(0, 0)

    def test_scale_does_not_change_the_original(self) -> None:
        v = Vector(1, 2)
        v.scale(10)
        assert v == Vector(1, 2)


class TestEquality:
    def test_different_dimensions_are_never_equal(self) -> None:
        assert Vector(1, 2) != Vector(1, 2, 0)

    def test_comparing_to_a_non_vector_is_not_equal(self) -> None:
        assert Vector(1, 2) != (1, 2)


class TestShow2D:
    def test_arrow_tips_land_on_the_components(self) -> None:
        Vector(3, 4).show(Vector(-2, 1))
        tips = [arrow.xy for arrow in arrows(current_axes())]
        assert tips == [(3, 4), (-2, 1)]

    def test_arrows_start_at_the_origin(self) -> None:
        Vector(3, 4).show()
        (arrow,) = arrows(current_axes())
        assert arrow.xyann == (0.0, 0.0)

    def test_legend_reports_magnitude_and_angle(self) -> None:
        Vector(3, 4).show()
        (line,) = legend_lines(current_axes())
        assert "|v0| = 5.000" in line
        assert "θ = 53.1°" in line

    def test_default_labels_are_numbered(self) -> None:
        Vector(1, 0).show(Vector(0, 1))
        assert [line.split()[0] for line in legend_lines(current_axes())] == [
            "v0",
            "v1",
        ]

    def test_custom_labels_fill_in_from_the_first_vector(self) -> None:
        Vector(1, 0).show(Vector(0, 1), labels=["east"])
        assert [line.split()[0] for line in legend_lines(current_axes())] == [
            "east",
            "v1",
        ]

    def test_title_defaults_and_can_be_set(self) -> None:
        Vector(1, 1).show()
        assert current_axes().get_title() == "Vectors"
        plt.close("all")
        Vector(1, 1).show(title="Mine")
        assert current_axes().get_title() == "Mine"

    def test_each_vector_gets_its_own_palette_colour(self) -> None:
        Vector(1, 0).show(Vector(0, 1))
        colours = [arrow_shape(a).get_edgecolor() for a in arrows(current_axes())]
        assert colours[0] != colours[1]

    def test_view_grows_to_contain_large_vectors(self) -> None:
        Vector(30, 0).show()
        low, high = current_axes().get_xlim()
        assert high > 30
        assert low == -high

    def test_view_has_a_minimum_size_for_tiny_vectors(self) -> None:
        Vector(0.1, 0.1).show()
        _, high = current_axes().get_xlim()
        assert high >= 1.5

    def test_fixed_limit_pins_the_grid(self) -> None:
        Vector(1, 1).show(fixed_limit=10)
        ax = current_axes()
        assert ax.get_xlim() == pytest.approx((-10.5, 10.5))
        assert ax.get_xticks().max() == 10

    def test_angle_arc_is_drawn_for_the_first_vector(self) -> None:
        Vector(1, 1).show()
        assert "45.0°" in captions(current_axes())

    def test_uses_the_house_style(self) -> None:
        Vector(1, 1).show()
        assert plt.gcf().get_facecolor()[:3] == pytest.approx(to_rgb(style.BACKGROUND))

    def test_rejects_a_4d_vector(self) -> None:
        with pytest.raises(NotImplementedError, match="2D and 3D"):
            Vector(1, 2, 3, 4).show()

    def test_rejects_mixed_dimensions(self) -> None:
        with pytest.raises(NotImplementedError, match="must be 2D"):
            Vector(1, 2).show(Vector(1, 2, 3))


class TestShow3D:
    def test_opens_a_3d_axes(self) -> None:
        Vector(1, 2, 3).show()
        assert current_axes().name == "3d"

    def test_legend_reports_components_and_magnitude(self) -> None:
        Vector(1, 2, 2).show()
        (line,) = legend_lines(current_axes())
        assert "(+1.00, +2.00, +2.00)" in line
        assert "|v0| = 3.000" in line

    def test_title_defaults_and_can_be_set(self) -> None:
        Vector(1, 2, 3).show()
        assert current_axes().get_title() == "Vectors (3D)"
        plt.close("all")
        Vector(1, 2, 3).show(title="Mine")
        assert current_axes().get_title() == "Mine"

    def test_limits_are_symmetric_and_contain_every_vector(self) -> None:
        Vector(1, 2, 3).show(Vector(-8, 0, 1))
        ax = current_axes()
        assert isinstance(ax, Axes3D)
        for limits in (ax.get_xlim(), ax.get_ylim(), ax.get_zlim()):
            assert limits[0] == -limits[1]
            assert limits[1] > 8

    def test_custom_labels_fill_in_from_the_first_vector(self) -> None:
        Vector(1, 0, 0).show(Vector(0, 1, 0), labels=["i"])
        assert [line.split()[0] for line in legend_lines(current_axes())] == ["i", "v1"]

    def test_rejects_a_2d_companion(self) -> None:
        with pytest.raises(ValueError, match="must be 3D"):
            Vector(1, 2, 3).show(Vector(1, 2))


class TestShowAddition:
    def test_draws_a_then_b_from_a_s_tip_then_the_sum(self) -> None:
        Vector(3, 4).show_addition(Vector(1, -2))
        a, b, total = arrows(current_axes())
        assert (a.xyann, a.xy) == ((0, 0), (3, 4))
        assert (b.xyann, b.xy) == ((3, 4), (4, 2))  # tip to tail
        assert (total.xyann, total.xy) == ((0, 0), (4, 2))

    def test_the_sum_arrow_is_heavier(self) -> None:
        Vector(3, 4).show_addition(Vector(1, -2))
        a, _, total = arrows(current_axes())
        assert arrow_shape(total).get_linewidth() > arrow_shape(a).get_linewidth()

    def test_legend_states_the_sum(self) -> None:
        Vector(3, 4).show_addition(Vector(1, -2))
        assert legend_lines(current_axes())[-1] == "a + b = (+4.00, +2.00)"

    def test_labels_and_title(self) -> None:
        Vector(3, 4).show_addition(Vector(1, -2))
        ax = current_axes()
        assert captions(ax) == ["a", "b", "a + b"]
        assert ax.get_title() == "Vector Addition: tip to tail"

    def test_rejects_3d(self) -> None:
        with pytest.raises(NotImplementedError, match="2D vectors only"):
            Vector(1, 2, 3).show_addition(Vector(1, 2, 3))

    def test_rejects_a_3d_second_vector(self) -> None:
        with pytest.raises(NotImplementedError, match="show_addition"):
            Vector(1, 2).show_addition(Vector(1, 2, 3))


class TestShowDotProduct:
    def test_legend_agrees_with_the_math(self) -> None:
        a, b = Vector(3, 4), Vector(1, 0)
        a.show_dot_product(b)
        lines = legend_lines(current_axes())
        proj = a.project_onto(b)
        assert f"({proj.x:+.2f}, {proj.y:+.2f})" in lines[2]
        assert f"a · b = {a.dot(b):.3f}" in lines[3]
        assert f"angle = {a.angle_to(b):.1f}°" in lines[3]

    def test_draws_a_b_and_the_projection(self) -> None:
        Vector(3, 4).show_dot_product(Vector(1, 0))
        tips = [arrow.xy for arrow in arrows(current_axes())]
        assert tips[:2] == [(3, 4), (1, 0)]
        assert tips[2] == pytest.approx((3, 0))

    def test_perpendicular_vectors_have_no_projection_arrow(self) -> None:
        Vector(0, 2).show_dot_product(Vector(3, 0))
        ax = current_axes()
        assert len(arrows(ax)) == 2
        assert "proj" not in captions(ax)
        assert "a · b = 0.000" in legend_lines(ax)[3]

    def test_labels_the_angle_between_them(self) -> None:
        Vector(3, 4).show_dot_product(Vector(1, 0))
        assert "53.1°" in captions(current_axes())

    def test_antiparallel_vectors_project_backwards(self) -> None:
        Vector(2, 0).show_dot_product(Vector(-1, 0))
        tips = [arrow.xy for arrow in arrows(current_axes())]
        assert tips[2] == pytest.approx((2, 0))  # projection of a onto b's line
        assert "a · b = -2.000" in legend_lines(current_axes())[3]

    def test_title(self) -> None:
        Vector(3, 4).show_dot_product(Vector(1, 0))
        assert current_axes().get_title() == "Dot Product: measuring alignment"

    def test_rejects_3d(self) -> None:
        with pytest.raises(NotImplementedError, match="show_dot_product"):
            Vector(1, 2, 3).show_dot_product(Vector(1, 2, 3))
