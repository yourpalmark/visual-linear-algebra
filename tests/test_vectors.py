"""
Tests for the Vector class.
These verify the math is right before you trust the visuals.
"""

import numpy as np
import pytest

from linalg import Vector


class TestConstruction:
    def test_2d(self) -> None:
        v = Vector(3, 4)
        assert v.x == 3.0
        assert v.y == 4.0
        assert v.dim == 2

    def test_3d(self) -> None:
        v = Vector(1, 2, 3)
        assert v.x == 1.0
        assert v.y == 2.0
        assert v.z == 3.0
        assert v.dim == 3

    def test_nd(self) -> None:
        v = Vector(1, 2, 3, 4, 5)
        assert v.dim == 5
        assert v[4] == 5.0

    def test_empty_raises(self) -> None:
        with pytest.raises(ValueError, match="at least one component"):
            Vector()

    def test_z_on_2d_raises(self) -> None:
        with pytest.raises(AttributeError):
            _ = Vector(1, 2).z

    def test_y_on_1d_raises(self) -> None:
        with pytest.raises(AttributeError):
            _ = Vector(1).y


class TestIndexingAndProperties:
    def test_getitem(self) -> None:
        v = Vector(3, 4, 5)
        assert v[0] == 3.0
        assert v[1] == 4.0
        assert v[2] == 5.0

    def test_len(self) -> None:
        assert len(Vector(1, 2)) == 2
        assert len(Vector(1, 2, 3)) == 3
        assert len(Vector(1, 2, 3, 4, 5)) == 5

    def test_components_returns_array(self) -> None:
        v = Vector(3, 4)
        c = v.components
        assert isinstance(c, np.ndarray)
        assert list(c) == [3.0, 4.0]

    def test_components_is_copy(self) -> None:
        v = Vector(3, 4)
        c = v.components
        c[0] = 99.0
        assert v.x == 3.0  # original unchanged

    def test_repr_2d(self) -> None:
        assert repr(Vector(3, 4)) == "Vector(3, 4)"

    def test_repr_3d(self) -> None:
        assert repr(Vector(1, 2, 3)) == "Vector(1, 2, 3)"

    def test_repr_float(self) -> None:
        assert repr(Vector(1.5, 2.5)) == "Vector(1.5, 2.5)"


class TestArithmetic:
    def test_add_2d(self) -> None:
        assert Vector(1, 2) + Vector(3, 4) == Vector(4, 6)

    def test_add_3d(self) -> None:
        assert Vector(1, 2, 3) + Vector(4, 5, 6) == Vector(5, 7, 9)

    def test_add_negative(self) -> None:
        assert Vector(1, -3) + Vector(-1, 3) == Vector(0, 0)

    def test_add_dimension_mismatch_raises(self) -> None:
        with pytest.raises(ValueError, match="same dimension"):
            Vector(1, 2) + Vector(1, 2, 3)

    def test_subtract(self) -> None:
        assert Vector(5, 7) - Vector(2, 3) == Vector(3, 4)

    def test_subtract_dimension_mismatch_raises(self) -> None:
        with pytest.raises(ValueError, match="same dimension"):
            Vector(1, 2) - Vector(1, 2, 3)

    def test_scalar_multiply(self) -> None:
        assert Vector(2, 3) * 2 == Vector(4, 6)

    def test_scalar_multiply_left(self) -> None:
        assert 3 * Vector(1, 2) == Vector(3, 6)

    def test_scalar_multiply_3d(self) -> None:
        assert Vector(1, 2, 3) * 2 == Vector(2, 4, 6)

    def test_scalar_zero(self) -> None:
        assert Vector(5, 5) * 0 == Vector(0, 0)

    def test_negate(self) -> None:
        assert -Vector(3, -4) == Vector(-3, 4)

    def test_negate_3d(self) -> None:
        assert -Vector(1, 2, 3) == Vector(-1, -2, -3)

    def test_eq_same_dimension(self) -> None:
        assert Vector(1, 2) == Vector(1, 2)

    def test_eq_different_dimension(self) -> None:
        assert Vector(1, 2) != Vector(1, 2, 0)


class TestMagnitude:
    def test_3_4_5_triangle(self) -> None:
        assert Vector(3, 4).magnitude() == pytest.approx(5.0)

    def test_unit_vector_on_axis(self) -> None:
        assert Vector(1, 0).magnitude() == pytest.approx(1.0)
        assert Vector(0, 1).magnitude() == pytest.approx(1.0)

    def test_zero_vector(self) -> None:
        assert Vector(0, 0).magnitude() == pytest.approx(0.0)

    def test_magnitude_is_always_positive(self) -> None:
        assert Vector(-3, -4).magnitude() == pytest.approx(5.0)

    def test_3d_magnitude(self) -> None:
        # 1² + 2² + 2² = 9, sqrt(9) = 3
        assert Vector(1, 2, 2).magnitude() == pytest.approx(3.0)

    def test_nd_magnitude(self) -> None:
        # All ones: sqrt(n)
        v = Vector(1, 1, 1, 1)
        assert v.magnitude() == pytest.approx(2.0)


class TestNormalize:
    def test_normalized_has_unit_length(self) -> None:
        assert Vector(3, 4).normalize().magnitude() == pytest.approx(1.0)

    def test_normalized_direction_preserved(self) -> None:
        v = Vector(3, 4)
        n = v.normalize()
        assert n.x / n.y == pytest.approx(v.x / v.y)

    def test_already_unit_vector(self) -> None:
        assert Vector(1, 0).normalize() == Vector(1, 0)

    def test_zero_vector_raises(self) -> None:
        with pytest.raises(ValueError, match="zero vector"):
            Vector(0, 0).normalize()

    def test_normalize_3d(self) -> None:
        n = Vector(1, 2, 2).normalize()
        assert n.magnitude() == pytest.approx(1.0)

    def test_normalize_nd(self) -> None:
        n = Vector(1, 1, 1, 1).normalize()
        assert n.magnitude() == pytest.approx(1.0)


class TestDotProduct:
    def test_parallel_vectors(self) -> None:
        assert Vector(1, 0).dot(Vector(5, 0)) == pytest.approx(5.0)

    def test_perpendicular_vectors_are_zero(self) -> None:
        assert Vector(1, 0).dot(Vector(0, 1)) == pytest.approx(0.0)

    def test_dot_product_formula(self) -> None:
        # a · b = ax*bx + ay*by
        assert Vector(2, 3).dot(Vector(4, -1)) == pytest.approx(2 * 4 + 3 * (-1))

    def test_dot_product_is_commutative(self) -> None:
        a = Vector(2, 3)
        b = Vector(-1, 4)
        assert a.dot(b) == pytest.approx(b.dot(a))

    def test_opposite_vectors_negative(self) -> None:
        assert Vector(1, 0).dot(Vector(-1, 0)) == pytest.approx(-1.0)

    def test_dot_product_3d(self) -> None:
        # (1,2,3) · (4,5,6) = 4 + 10 + 18 = 32
        assert Vector(1, 2, 3).dot(Vector(4, 5, 6)) == pytest.approx(32.0)

    def test_dot_product_nd(self) -> None:
        a = Vector(1, 0, 0, 1)
        b = Vector(0, 1, 0, 1)
        assert a.dot(b) == pytest.approx(1.0)

    def test_dot_dimension_mismatch_raises(self) -> None:
        with pytest.raises(ValueError, match="same dimension"):
            Vector(1, 2).dot(Vector(1, 2, 3))


class TestCrossProduct:
    def test_standard_basis_vectors(self) -> None:
        # x̂ × ŷ = ẑ
        i = Vector(1, 0, 0)
        j = Vector(0, 1, 0)
        k = Vector(0, 0, 1)
        assert i.cross(j) == k

    def test_anticommutative(self) -> None:
        # a × b = -(b × a)
        a = Vector(1, 2, 3)
        b = Vector(4, 5, 6)
        assert a.cross(b) == -b.cross(a)

    def test_parallel_vectors_give_zero(self) -> None:
        a = Vector(1, 0, 0)
        b = Vector(2, 0, 0)
        assert a.cross(b) == Vector(0, 0, 0)

    def test_magnitude_equals_parallelogram_area(self) -> None:
        # Unit vectors at 90° form a unit square with area = 1
        i = Vector(1, 0, 0)
        j = Vector(0, 1, 0)
        assert i.cross(j).magnitude() == pytest.approx(1.0)

    def test_cross_product_formula(self) -> None:
        a = Vector(2, 3, 4)
        b = Vector(5, 6, 7)
        result = a.cross(b)
        # (3*7 - 4*6, 4*5 - 2*7, 2*6 - 3*5) = (-3, 6, -3)
        assert result == Vector(-3, 6, -3)

    def test_cross_requires_3d(self) -> None:
        with pytest.raises(ValueError, match="requires 3D"):
            Vector(1, 2).cross(Vector(3, 4))

    def test_cross_requires_both_3d(self) -> None:
        with pytest.raises(ValueError, match="requires 3D"):
            Vector(1, 2, 3).cross(Vector(1, 2))


class TestAngles:
    def test_angle_of_right_vector(self) -> None:
        assert Vector(1, 0).angle() == pytest.approx(0.0)

    def test_angle_of_up_vector(self) -> None:
        assert Vector(0, 1).angle() == pytest.approx(90.0)

    def test_angle_45_degrees(self) -> None:
        assert Vector(1, 1).angle() == pytest.approx(45.0)

    def test_angle_raises_for_3d(self) -> None:
        with pytest.raises(ValueError, match="only defined for 2D"):
            Vector(1, 0, 0).angle()

    def test_angle_to_perpendicular(self) -> None:
        assert Vector(1, 0).angle_to(Vector(0, 1)) == pytest.approx(90.0)

    def test_angle_to_parallel(self) -> None:
        assert Vector(1, 0).angle_to(Vector(3, 0)) == pytest.approx(0.0)

    def test_angle_to_opposite(self) -> None:
        assert Vector(1, 0).angle_to(Vector(-1, 0)) == pytest.approx(180.0)

    def test_angle_to_works_in_3d(self) -> None:
        i = Vector(1, 0, 0)
        j = Vector(0, 1, 0)
        assert i.angle_to(j) == pytest.approx(90.0)

    def test_angle_to_works_in_nd(self) -> None:
        a = Vector(1, 0, 0, 0)
        b = Vector(0, 1, 0, 0)
        assert a.angle_to(b) == pytest.approx(90.0)


class TestProjection:
    def test_project_onto_axis(self) -> None:
        assert Vector(3, 4).project_onto(Vector(1, 0)) == Vector(3, 0)

    def test_project_onto_itself(self) -> None:
        v = Vector(2, 3)
        assert v.project_onto(v).magnitude() == pytest.approx(v.magnitude())

    def test_project_perpendicular_is_zero(self) -> None:
        p = Vector(0, 5).project_onto(Vector(1, 0))
        assert p.magnitude() == pytest.approx(0.0)

    def test_project_3d(self) -> None:
        # (1,2,3) projected onto x-axis = (1,0,0)
        p = Vector(1, 2, 3).project_onto(Vector(1, 0, 0))
        assert p == Vector(1, 0, 0)

    def test_project_dimension_mismatch_raises(self) -> None:
        with pytest.raises(ValueError, match="same dimension"):
            Vector(1, 2).project_onto(Vector(1, 2, 3))
