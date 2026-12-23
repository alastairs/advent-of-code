import pytest

from year_2019.day_03 import (
    distance_to_closest_intersection,
    fewest_steps_to_an_intersection,
    path_of,
    steps_to,
)


@pytest.mark.parametrize(
    ("first_wire", "second_wire", "distance"),
    [
        pytest.param("U1,R2", "R1,U2", 1 + 1, id="NE"),
        pytest.param("D1,R3", "R2,D2", 2 + 1, id="SE"),
        pytest.param("D1,L3", "L2,D2", 2 + 1, id="SW"),
        pytest.param("U1,L3", "L2,U2", 2 + 1, id="NW"),
    ],
)
def test_wires_that_cross_once_give_the_distance_to_that_intersection(
    first_wire: str, second_wire: str, distance: int
) -> None:
    """
    NE     SE      SW      NW
    .|.    o-+.    .+-o    .|..
    +X-    +-X-    -X-+    -X-+
    o+.    ..|.    .|..    .+-o
    """
    assert distance_to_closest_intersection(first_wire, second_wire) == distance


@pytest.mark.parametrize(
    ("first_wire", "second_wire", "distance"),
    [
        pytest.param("R8,U5,L5,D3", "U7,R6,D4,L4", 3 + 3, id="first example"),
        pytest.param(
            "R75,D30,R83,U83,L12,D49,R71,U7,L72",
            "U62,R66,U55,R34,D71,R55,D58,R83",
            159,
            id="second example",
        ),
        pytest.param(
            "R98,U47,R26,D63,R33,U87,L62,D20,R33,U53,R51",
            "U98,R91,D20,R16,D67,R40,U7,R15,U6,R7",
            135,
            id="third example",
        ),
    ],
)
def test_wires_that_cross_more_than_once_give_the_distance_to_the_closest_intersection(
    first_wire: str, second_wire: str, distance: int
) -> None:
    """
    first example
    ...........
    .+-----+...
    .|.....|...
    .|..+--X-+.
    .|..|..|.|.
    .|.-X--+.|.
    .|..|....|.
    .|.......|.
    .o-------+.
    ...........
    """
    assert distance_to_closest_intersection(first_wire, second_wire) == distance


def test_the_central_port_is_not_an_intersection_when_both_wires_return_to_it() -> None:
    """
    .+-+.
    +X-X+
    +o-+|
    .+--+
    """
    assert distance_to_closest_intersection("R2,U2,L2,D2", "D1,R3,U2,L4,D1,R1") == 0 + 1


def test_a_wire_crossing_itself_is_not_an_intersection() -> None:
    """
    ..+-+
    ..|.|
    o-|-+
    +-X-.
    ..|..
    """
    assert distance_to_closest_intersection("R4,U2,L2,D4", "D1,R3") == 2 + 1


def test_a_wire_going_right_3_passes_through_every_point_on_the_way() -> None:
    """
    o---
    """
    assert path_of(wire="R3") == [(1, 0), (2, 0), (3, 0)]


def test_a_wire_can_go_up() -> None:
    """
    |
    |
    |
    o
    """
    assert path_of(wire="U3") == [(0, 1), (0, 2), (0, 3)]


def test_a_wire_can_go_left() -> None:
    """
    ---o
    """
    assert path_of(wire="L3") == [(-1, 0), (-2, 0), (-3, 0)]


def test_a_wire_can_go_down() -> None:
    """
    o
    |
    |
    |
    """
    assert path_of(wire="D3") == [(0, -1), (0, -2), (0, -3)]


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
        _ = path_of(wire="F3")


def test_the_steps_to_a_point_are_the_grid_squares_entered_to_reach_it() -> None:
    """
    ...+----+
    ...|....|
    ...X....|
    ...|....|
    ........|
    o-------+
    """
    assert steps_to((3, 3), wire="R8,U5,L5,D3") == 8 + 5 + 5 + 2


def test_the_steps_to_a_point_visited_twice_are_from_the_first_visit() -> None:
    """
    ..+-+
    ..|.|
    o-|-+
    ..|..
    """
    assert steps_to((2, 0), wire="R4,U2,L2,D3") == 2


@pytest.mark.parametrize(
    ("first_wire", "second_wire", "steps"),
    [
        pytest.param("U1,R2", "R1,U2", 2 + 2, id="direct"),
        pytest.param("U2,R2,D3", "R3", 6 + 2, id="detour"),
    ],
)
def test_the_steps_to_an_intersection_are_both_wires_steps_added_together(
    first_wire: str, second_wire: str, steps: int
) -> None:
    """
    direct    detour
    .|.       +-+.
    +X-       |.|.
    o+.       o-X-
    ...       ..|.
    """
    assert fewest_steps_to_an_intersection(first_wire, second_wire) == steps


@pytest.mark.parametrize(
    ("first_wire", "second_wire", "steps"),
    [
        pytest.param("R8,U5,L5,D3", "U7,R6,D4,L4", 15 + 15, id="first example"),
        pytest.param(
            "R75,D30,R83,U83,L12,D49,R71,U7,L72",
            "U62,R66,U55,R34,D71,R55,D58,R83",
            610,
            id="second example",
        ),
        pytest.param(
            "R98,U47,R26,D63,R33,U87,L62,D20,R33,U53,R51",
            "U98,R91,D20,R16,D67,R40,U7,R15,U6,R7",
            410,
            id="third example",
        ),
    ],
)
def test_the_fewest_steps_can_be_to_an_intersection_that_is_not_the_closest(
    first_wire: str, second_wire: str, steps: int
) -> None:
    """
    first example
    ...........
    .+-----+...
    .|.....|...
    .|..+--X-+.
    .|..|..|.|.
    .|.-X--+.|.
    .|..|....|.
    .|.......|.
    .o-------+.
    ...........
    """
    assert fewest_steps_to_an_intersection(first_wire, second_wire) == steps
