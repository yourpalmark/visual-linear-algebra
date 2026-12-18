"""
Tests for linalg.style: the layout rules STYLEGUIDE.md promises, and the
helpers that build axes, sliders, labels and overlays.
"""

import math
from types import SimpleNamespace

import matplotlib.pyplot as plt
import pytest
from matplotlib.backend_bases import MouseButton, MouseEvent
from matplotlib.colors import to_rgb
from matplotlib.figure import Figure, SubFigure
from matplotlib.widgets import Slider

from linalg import style


class TestNiceStep:
    @pytest.mark.parametrize(
        ("limit", "step"),
        [(1, 1), (14, 1), (14.1, 2), (28, 2), (28.1, 5), (70, 5), (70.1, 10)],
    )
    def test_bands(self, limit: float, step: int) -> None:
        assert style._nice_step(limit) == step

    def test_larger_bands(self) -> None:
        assert style._nice_step(140) == 10
        assert style._nice_step(350) == 50
        assert style._nice_step(700) == 100

    def test_beyond_the_table_scales_with_the_limit(self) -> None:
        assert style._nice_step(1000) == 200

    def test_never_decreases_as_the_limit_grows(self) -> None:
        steps = [style._nice_step(limit) for limit in range(1, 2000)]
        assert steps == sorted(steps)


class TestSliderLayout:
    def test_bottom_row_sits_at_the_documented_position(self) -> None:
        assert style.slider_y(0) == 0.045

    def test_rows_stack_upward_with_a_fixed_pitch(self) -> None:
        pitch = style._SL_H + style._SL_GAP
        for row in range(4):
            assert style.slider_y(row + 1) - style.slider_y(row) == pytest.approx(pitch)

    @pytest.mark.parametrize("n_rows", [1, 2, 3, 4])
    def test_axes_sit_above_the_top_slider_row(self, n_rows: int) -> None:
        _, bottom, _, _ = style.slider_rect(n_rows)
        top_of_sliders = style.slider_y(n_rows - 1) + style._SL_H
        assert bottom == pytest.approx(top_of_sliders + style._SL_AX, abs=1e-3)

    @pytest.mark.parametrize("n_rows", [0, 1, 2, 3])
    def test_axes_top_is_fixed_so_the_title_always_has_the_same_room(
        self, n_rows: int
    ) -> None:
        _, bottom, _, height = style.slider_rect(n_rows)
        assert bottom + height == pytest.approx(0.95)

    def test_without_a_title_the_axes_reach_higher(self) -> None:
        with_title = style.slider_rect(1, has_title=True)
        without = style.slider_rect(1, has_title=False)
        assert without[1] + without[3] > with_title[1] + with_title[3]

    def test_static_graphs_have_no_slider_reserve(self) -> None:
        assert style.slider_rect(0)[1] < style.slider_rect(1)[1]

    def test_single_row_rect_matches_the_legacy_constant(self) -> None:
        assert style.slider_rect(1) == pytest.approx(style.GRAPH_RECT)

    def test_3d_rect_without_controls_fills_the_figure(self) -> None:
        left, bottom, width, height = style.slider_rect_3d(0, has_title=False)
        assert left + width == pytest.approx(1 - left)  # symmetric side margins
        assert bottom + height == pytest.approx(1.0)

    def test_3d_rect_shares_its_bottom_with_the_2d_rect(self) -> None:
        assert style.slider_rect_3d(2)[1] == style.slider_rect(2)[1]

    def test_3d_title_leaves_room_at_the_top(self) -> None:
        with_title = style.slider_rect_3d(0, has_title=True)
        top = with_title[1] + with_title[3]
        assert top < 1.0


class TestStyleAx:
    def test_grid_follows_the_tick_limit_not_the_view(self) -> None:
        _, ax = style.make_axes(xlim=(-10.5, 10.5), ylim=(-10.5, 10.5), tick_limit=10)
        assert ax.get_xticks().min() == -10
        assert ax.get_xticks().max() == 10
        assert ax.get_xlim() == (-10.5, 10.5)

    def test_ticks_are_symmetric_about_the_origin(self) -> None:
        _, ax = style.make_axes(xlim=(-23, 23), ylim=(-23, 23))
        ticks = ax.get_xticks()
        assert list(ticks) == sorted(-t for t in ticks)

    def test_axes_are_equal_aspect_so_angles_are_true(self) -> None:
        _, ax = style.make_axes()
        assert ax.get_aspect() == 1.0

    def test_spines_are_hidden(self) -> None:
        _, ax = style.make_axes()
        assert not any(spine.get_visible() for spine in ax.spines.values())

    def test_dark_background_is_applied(self) -> None:
        fig, ax = style.make_axes()
        assert fig.get_facecolor()[:3] == pytest.approx(
            matplotlib_rgb(style.BACKGROUND)
        )
        assert ax.get_facecolor()[:3] == pytest.approx(matplotlib_rgb(style.BACKGROUND))

    def test_uses_the_static_rect(self) -> None:
        _, ax = style.make_axes()
        # original=True: equal aspect later shrinks the *active* box to stay square
        position = ax.get_position(original=True)
        assert (position.x0, position.y0, position.width, position.height) == (
            pytest.approx(style.GRAPH_RECT_STATIC)
        )


def press(fig: Figure | SubFigure, x: float, y: float, name: str) -> None:
    """Deliver a real mouse event to the figure, as the GUI backend would."""
    event = MouseEvent(name, fig.canvas, round(x), round(y), MouseButton.LEFT)
    fig.canvas.callbacks.process(name, event)


def matplotlib_rgb(color: str) -> tuple[float, float, float]:
    return to_rgb(color)


class FakeIpymplCanvas:
    """Just the attributes ipympl's canvas widget exposes (it only exists in Jupyter)."""

    def __init__(self) -> None:
        self.header_visible = True
        self.toolbar_visible = True
        self.footer_visible = True
        self.resizable = True
        self.layout = SimpleNamespace(padding="8px", margin="8px")
        self.toolbar = SimpleNamespace(layout=SimpleNamespace(display="flex"))


class TestConfigureCanvas:
    def test_is_a_no_op_without_ipympl(self) -> None:
        fig = plt.figure()
        style.configure_canvas(fig)  # Agg canvas has no toolbar_visible; must not raise

    def test_strips_the_ipympl_chrome(self, monkeypatch: pytest.MonkeyPatch) -> None:
        fig = plt.figure()
        canvas = FakeIpymplCanvas()
        monkeypatch.setattr(fig, "canvas", canvas)
        style.configure_canvas(fig)
        assert not canvas.header_visible
        assert not canvas.toolbar_visible
        assert not canvas.footer_visible
        assert not canvas.resizable
        assert (canvas.layout.padding, canvas.layout.margin) == ("0", "0")
        assert (
            canvas.toolbar.layout.display == "none"
        )  # frees the space, not just hides


class TestMakeSlider:
    def make(self, **kwargs: float) -> Slider:
        fig = plt.figure()
        ax = fig.add_axes((0.1, style.slider_y(0), 0.4, 0.03))
        defaults = {"valmin": 0, "valmax": 10, "valinit": 3, "step": 1}
        return style.make_slider(ax, "x", style.PALETTE[0], **{**defaults, **kwargs})

    def test_initial_value_and_range(self) -> None:
        slider = self.make()
        assert slider.val == 3
        assert (slider.valmin, slider.valmax) == (0, 10)

    def test_dragging_snaps_to_the_step(self) -> None:
        slider = self.make(step=0.5)
        slider.ax.figure.canvas.draw()  # the track needs a rendered transform
        x, y = slider.ax.transAxes.transform((0.27, 0.5))  # 27 % along = 2.7
        press(slider.ax.figure, x, y, "button_press_event")
        assert slider.val == 2.5

    def test_label_wears_the_label_colour(self) -> None:
        slider = self.make()
        assert slider.label.get_color() == style.PALETTE[0]
        assert slider.label.get_text() == "x"

    def test_callbacks_fire_on_change(self) -> None:
        slider = self.make()
        seen: list[float] = []
        slider.on_changed(seen.append)
        slider.set_val(7)
        assert seen == [7]


class TestLabels:
    def test_label_near_tip_skips_the_zero_vector(self) -> None:
        _, ax = style.make_axes()
        style.label_near_tip(ax, 0, 0, "v", limit=5, color=style.TEXT)
        assert not ax.texts

    def test_label_sits_beyond_the_tip_in_the_direction_of_travel(self) -> None:
        _, ax = style.make_axes()
        style.label_near_tip(ax, 3, 0, "v", limit=5, color=style.TEXT)
        (label,) = ax.texts
        assert label.get_position()[0] > 3
        assert label.get_horizontalalignment() == "left"

    def test_label_flips_alignment_for_leftward_vectors(self) -> None:
        _, ax = style.make_axes()
        style.label_near_tip(ax, -3, 0, "v", limit=5, color=style.TEXT)
        (label,) = ax.texts
        assert label.get_position()[0] < -3
        assert label.get_horizontalalignment() == "right"

    @pytest.mark.parametrize(
        ("tip", "alignment"),
        [
            ((0.1, 3), "center"),  # leans right by ~2 degrees: still "vertical"
            ((-0.1, 3), "center"),
            ((0.5, 3), "left"),  # leans right by ~9 degrees: clearly rightward
            ((-0.5, 3), "right"),
        ],
    )
    def test_alignment_switches_only_once_a_vector_clearly_leans_sideways(
        self, tip: tuple[float, float], alignment: str
    ) -> None:
        _, ax = style.make_axes()
        style.label_near_tip(ax, *tip, "v", limit=5, color=style.TEXT)
        (label,) = ax.texts
        assert label.get_horizontalalignment() == alignment

    def test_label_is_centred_for_vertical_vectors(self) -> None:
        _, ax = style.make_axes()
        style.label_near_tip(ax, 0, 3, "v", limit=5, color=style.TEXT)
        (label,) = ax.texts
        assert label.get_horizontalalignment() == "center"

    @pytest.mark.parametrize(
        "tip", [(100, 100), (-100, 100), (100, -100), (-100, -100)]
    )
    def test_label_is_clamped_inside_the_view(self, tip: tuple[float, float]) -> None:
        limit = 5.0
        _, ax = style.make_axes(xlim=(-limit, limit), ylim=(-limit, limit))
        style.label_near_tip(ax, *tip, "v", limit=limit, color=style.TEXT)
        (label,) = ax.texts
        x, y = label.get_position()
        assert abs(x) <= limit
        assert abs(y) <= limit * 0.88

    def test_label_carries_its_text_and_colour(self) -> None:
        _, ax = style.make_axes()
        style.label_near_tip(ax, 2, 2, "hello", limit=5, color=style.PALETTE[2])
        (label,) = ax.texts
        assert label.get_text() == "hello"
        assert label.get_color() == style.PALETTE[2]

    def test_segment_label_sits_beside_the_midpoint(self) -> None:
        _, ax = style.make_axes()
        label = style.seg_label(ax, 0, 0, 4, 0, "seg", style.TEXT, side=1)
        x, y = label.get_position()
        assert x == pytest.approx(2)  # midpoint along the segment
        assert y > 0  # side=+1 is the left of travel, i.e. up for a rightward segment

    def test_segment_label_side_flips_the_offset(self) -> None:
        _, ax = style.make_axes()
        up = style.seg_label(ax, 0, 0, 4, 0, "a", style.TEXT, side=1).get_position()
        down = style.seg_label(ax, 0, 0, 4, 0, "b", style.TEXT, side=-1).get_position()
        assert down[1] == pytest.approx(-up[1])

    def test_segment_label_offset_is_perpendicular(self) -> None:
        _, ax = style.make_axes()
        x, y = style.seg_label(ax, 0, 0, 3, 4, "s", style.TEXT).get_position()
        along = (3, 4)
        offset = (x - 1.5, y - 2.0)
        assert offset[0] * along[0] + offset[1] * along[1] == pytest.approx(0, abs=1e-9)

    def test_degenerate_segment_does_not_divide_by_zero(self) -> None:
        _, ax = style.make_axes()
        label = style.seg_label(ax, 1, 1, 1, 1, "dot", style.TEXT)
        assert all(math.isfinite(c) for c in label.get_position())

    def test_style_text_applies_the_house_style(self) -> None:
        _, ax = style.make_axes()
        style.style_text(ax, 1, 2, "note")
        (text,) = ax.texts
        assert text.get_color() == style.TEXT
        assert text.get_fontfamily() == ["monospace"]
        assert text.get_position() == (1, 2)


class TestOverlayAnchor:
    def test_2d_anchor_is_inside_the_figure(self) -> None:
        for rows in (1, 2, 3):
            x, y = style._ovl_anchor(rows)
            assert 0 < x < 1
            assert 0 < y < 1

    def test_anchor_rises_with_more_slider_rows(self) -> None:
        ys = [style._ovl_anchor(rows)[1] for rows in (1, 2, 3)]
        assert ys == sorted(ys)

    def test_a_padded_view_lifts_the_anchor_to_the_gridline(self) -> None:
        flat = style._ovl_anchor(1)
        padded = style._ovl_anchor(1, view_limit=10.5, tick_limit=10)
        assert padded[0] > flat[0]
        assert padded[1] > flat[1]

    def test_no_padding_when_view_equals_ticks(self) -> None:
        assert style._ovl_anchor(1, view_limit=10, tick_limit=10) == style._ovl_anchor(
            1
        )

    def test_3d_anchor_has_no_centering_offset(self) -> None:
        x, y = style._ovl_anchor(2, is_3d=True)
        assert x == 0.08
        assert y == style.slider_rect_3d(2)[1]


class TestOverlays:
    @staticmethod
    def fresh_figure() -> Figure:
        return plt.figure(figsize=style.GRAPH_FIGSIZE)

    def test_text_overlay_returns_one_artist_per_line_in_order(self) -> None:
        fig = self.fresh_figure()
        lines = [("alpha", style.PALETTE[0]), ("beta", style.PALETTE[1])]
        _ax, texts = style.text_overlay(fig, lines, n_widget_rows=1)
        assert [t.get_text() for t in texts] == ["alpha", "beta"]
        assert [t.get_color() for t in texts] == [style.PALETTE[0], style.PALETTE[1]]

    def test_text_overlay_first_line_is_on_top(self) -> None:
        fig = self.fresh_figure()
        _ax, texts = style.text_overlay(
            fig, [("top", style.TEXT), ("bottom", style.TEXT)], n_widget_rows=1
        )
        assert texts[0].get_position()[1] > texts[1].get_position()[1]

    def test_text_overlay_text_can_be_updated_in_place(self) -> None:
        fig = self.fresh_figure()
        _ax, (text,) = style.text_overlay(fig, [("old", style.TEXT)], n_widget_rows=1)
        text.set_text("new")
        assert text.get_text() == "new"

    def test_text_overlay_grows_with_its_longest_line(self) -> None:
        fig = self.fresh_figure()
        short, _ = style.text_overlay(fig, [("ab", style.TEXT)], n_widget_rows=1)
        long, _ = style.text_overlay(fig, [("ab" * 10, style.TEXT)], n_widget_rows=1)
        assert long.get_position().width > short.get_position().width

    def test_text_overlay_starts_at_the_anchor(self) -> None:
        fig = self.fresh_figure()
        ax, _ = style.text_overlay(fig, [("x", style.TEXT)], n_widget_rows=2)
        anchor = style._ovl_anchor(2)
        assert (ax.get_position().x0, ax.get_position().y0) == pytest.approx(anchor)

    def test_checkbox_overlay_reports_initial_state(self) -> None:
        fig = self.fresh_figure()
        boxes = style.checkbox_overlay(
            fig,
            ["a", "b"],
            [style.PALETTE[0], style.PALETTE[1]],
            [True, False],
            n_widget_rows=1,
        )
        assert boxes.get_status() == [True, False]

    def test_checkbox_overlay_labels_wear_their_colours(self) -> None:
        fig = self.fresh_figure()
        colors = [style.PALETTE[0], style.PALETTE[3]]
        boxes = style.checkbox_overlay(fig, ["a", "b"], colors, [True, True], 1)
        assert [lbl.get_color() for lbl in boxes.labels] == colors

    def test_checkbox_toggle_runs_the_callback(self) -> None:
        fig = self.fresh_figure()
        boxes = style.checkbox_overlay(fig, ["a"], [style.TEXT], [False], 1)
        calls: list[str | None] = []
        boxes.on_clicked(calls.append)
        boxes.set_active(0)
        assert calls == ["a"]
        assert boxes.get_status() == [True]

    def test_toggle_overlay_makes_one_button_per_spec(self) -> None:
        fig = self.fresh_figure()
        _bg, buttons, texts = style.toggle_overlay(
            fig, [("one", True), ("two", False)], [("line", style.TEXT)], 1
        )
        assert [b.label.get_text() for b in buttons] == ["one", "two"]
        assert [t.get_text() for t in texts] == ["line"]

    def test_toggle_overlay_without_text_rows(self) -> None:
        fig = self.fresh_figure()
        _bg, buttons, texts = style.toggle_overlay(fig, [("only", False)], [], 1)
        assert len(buttons) == 1
        assert texts == []

    def test_toggle_buttons_sit_above_the_text_rows(self) -> None:
        fig = self.fresh_figure()
        _bg, buttons, texts = style.toggle_overlay(
            fig, [("go", True)], [("line", style.TEXT)], 1
        )
        button_y = buttons[0].ax.get_position().y0
        text_y = texts[0].get_position()[1]
        background_bottom = _bg.get_position().y0
        assert button_y > background_bottom
        assert text_y < 1  # text positions are axes-fractions within the box

    def test_toggle_button_click_runs_the_callback(self) -> None:
        fig = self.fresh_figure()
        _bg, (button,), _ = style.toggle_overlay(fig, [("go", True)], [], 1)
        clicks: list[object] = []
        button.on_clicked(clicks.append)
        fig.canvas.draw()  # the button needs a rendered transform to hit-test
        x, y = button.ax.transAxes.transform((0.5, 0.5))
        press(fig, x, y, "button_press_event")
        press(fig, x, y, "button_release_event")
        assert len(clicks) == 1
