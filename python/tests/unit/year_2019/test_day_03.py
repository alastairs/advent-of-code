import pytest

from year_2019.day_03 import distance_to_closest_intersection, points_on


def test_wires_that_cross_once_give_the_distance_to_that_intersection() -> None:
    """
    .|.
    +X-
    o+.
    """
    assert distance_to_closest_intersection("U1,R2", "R1,U2") == 1 + 1


def test_a_wire_going_right_1_reaches_the_next_point() -> None:
    """
    o-
    """
    assert points_on("R1") == [(1, 0)]


def test_a_wire_going_right_3_passes_through_every_point_on_the_way() -> None:
    """
    o---
    """
    assert points_on("R3") == [(1, 0), (2, 0), (3, 0)]


def test_a_wire_can_go_up() -> None:
    """
    |
    |
    |
    o
    """
    assert points_on("U3") == [(0, 1), (0, 2), (0, 3)]


def test_a_wire_can_go_left() -> None:
    """
    ---o
    """
    assert points_on("L3") == [(-1, 0), (-2, 0), (-3, 0)]


def test_a_wire_can_go_down() -> None:
    """
    o
    |
    |
    |
    """
    assert points_on("D3") == [(0, -1), (0, -2), (0, -3)]


def test_an_unsupported_direction_is_reported() -> None:
    with pytest.raises(KeyError, match="F"):
        _ = points_on("F3")
