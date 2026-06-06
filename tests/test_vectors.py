"""
Tests for the Vector class.
These verify the math is right before you trust the visuals.
"""

import math
import pytest
from linalg import Vector


class TestArithmetic:
    def test_add(self):
        assert Vector(1, 2) + Vector(3, 4) == Vector(4, 6)

    def test_add_negative(self):
        assert Vector(1, -3) + Vector(-1, 3) == Vector(0, 0)

    def test_subtract(self):
        assert Vector(5, 7) - Vector(2, 3) == Vector(3, 4)

    def test_scalar_multiply(self):
        assert Vector(2, 3) * 2 == Vector(4, 6)

    def test_scalar_multiply_left(self):
        assert 3 * Vector(1, 2) == Vector(3, 6)

    def test_scalar_zero(self):
        assert Vector(5, 5) * 0 == Vector(0, 0)

    def test_negate(self):
        assert -Vector(3, -4) == Vector(-3, 4)


class TestMagnitude:
    def test_3_4_5_triangle(self):
        # The classic Pythagorean triple — a 3-4-5 right triangle
        assert Vector(3, 4).magnitude() == pytest.approx(5.0)

    def test_unit_vector_on_axis(self):
        assert Vector(1, 0).magnitude() == pytest.approx(1.0)
        assert Vector(0, 1).magnitude() == pytest.approx(1.0)

    def test_zero_vector(self):
        assert Vector(0, 0).magnitude() == pytest.approx(0.0)

    def test_magnitude_is_always_positive(self):
        assert Vector(-3, -4).magnitude() == pytest.approx(5.0)


class TestNormalize:
    def test_normalized_has_unit_length(self):
        v = Vector(3, 4).normalize()
        assert v.magnitude() == pytest.approx(1.0)

    def test_normalized_direction_preserved(self):
        v = Vector(3, 4)
        n = v.normalize()
        # Normalized vector should point the same direction as original
        assert n.x / n.y == pytest.approx(v.x / v.y)

    def test_already_unit_vector(self):
        v = Vector(1, 0).normalize()
        assert v == Vector(1, 0)

    def test_zero_vector_raises(self):
        with pytest.raises(ValueError):
            Vector(0, 0).normalize()


class TestDotProduct:
    def test_parallel_vectors(self):
        # Same direction: dot product = product of magnitudes
        a = Vector(1, 0)
        b = Vector(5, 0)
        assert a.dot(b) == pytest.approx(5.0)

    def test_perpendicular_vectors_are_zero(self):
        # Perpendicular vectors share no direction — dot product is 0
        assert Vector(1, 0).dot(Vector(0, 1)) == pytest.approx(0.0)

    def test_dot_product_formula(self):
        # a · b = ax*bx + ay*by
        a = Vector(2, 3)
        b = Vector(4, -1)
        assert a.dot(b) == pytest.approx(2 * 4 + 3 * (-1))

    def test_dot_product_is_commutative(self):
        a = Vector(2, 3)
        b = Vector(-1, 4)
        assert a.dot(b) == pytest.approx(b.dot(a))

    def test_opposite_vectors_negative(self):
        a = Vector(1, 0)
        b = Vector(-1, 0)
        assert a.dot(b) == pytest.approx(-1.0)


class TestAngles:
    def test_angle_of_right_vector(self):
        assert Vector(1, 0).angle() == pytest.approx(0.0)

    def test_angle_of_up_vector(self):
        assert Vector(0, 1).angle() == pytest.approx(90.0)

    def test_angle_between_perpendiculars(self):
        assert Vector(1, 0).angle_to(Vector(0, 1)) == pytest.approx(90.0)

    def test_angle_between_parallel(self):
        assert Vector(1, 0).angle_to(Vector(3, 0)) == pytest.approx(0.0)

    def test_angle_between_opposite(self):
        assert Vector(1, 0).angle_to(Vector(-1, 0)) == pytest.approx(180.0)

    def test_angle_45_degrees(self):
        assert Vector(1, 1).angle() == pytest.approx(45.0)


class TestProjection:
    def test_project_onto_axis(self):
        # Projecting (3, 4) onto the x-axis gives (3, 0)
        p = Vector(3, 4).project_onto(Vector(1, 0))
        assert p == Vector(3, 0)

    def test_project_onto_itself(self):
        # A vector projected onto itself is itself
        v = Vector(2, 3)
        p = v.project_onto(v)
        assert p.magnitude() == pytest.approx(v.magnitude())

    def test_project_perpendicular_is_zero(self):
        # (0, 5) projected onto (1, 0) is zero — they share no direction
        p = Vector(0, 5).project_onto(Vector(1, 0))
        assert p.magnitude() == pytest.approx(0.0)
