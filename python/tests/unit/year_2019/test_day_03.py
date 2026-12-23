import pytest

from year_2019.day_03 import distance_to_closest_intersection, path_of, points_along


def test_wires_that_cross_once_give_the_distance_to_that_intersection() -> None:
    """
    .|.
    +X-
    o+.
    """
    assert distance_to_closest_intersection("U1,R2", "R1,U2") == 1 + 1


def test_a_wire_going_right_3_passes_through_every_point_on_the_way() -> None:
    """
    o---
    """
    assert points_along(move="R3") == [(1, 0), (2, 0), (3, 0)]


def test_a_wire_can_go_up() -> None:
    """
    |
    |
    |
    o
    """
    assert points_along(move="U3") == [(0, 1), (0, 2), (0, 3)]


def test_a_wire_can_go_left() -> None:
    """
    ---o
    """
    assert points_along(move="L3") == [(-1, 0), (-2, 0), (-3, 0)]


def test_a_wire_can_go_down() -> None:
    """
    o
    |
    |
    |
    """
    assert points_along(move="D3") == [(0, -1), (0, -2), (0, -3)]


def test_a_wire_can_turn_a_corner() -> None:
    """
     |
    o+
    """
    assert path_of(wire="R1,U1") == [(1, 0), (1, 1)]


def test_a_wire_carries_on_from_where_its_last_move_ended() -> None:
    """
    +-
    |
    o
    """
    assert path_of(wire="U2,R1") == [(0, 1), (0, 2), (1, 2)]


def test_a_wire_can_turn_more_than_one_corner() -> None:
    """
    --+
      |
    o-+
    """
    assert path_of(wire="R2,U2,L2") == [(1, 0), (2, 0), (2, 1), (2, 2), (1, 2), (0, 2)]


def test_an_unsupported_direction_is_reported() -> None:
    with pytest.raises(KeyError, match="F"):
        _ = points_along(move="F3")
