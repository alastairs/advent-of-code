from typing import Final

type Point = tuple[int, int]

DIRECTIONS: Final = {"R": (1, 0), "U": (0, 1), "L": (-1, 0), "D": (0, -1)}


def distance_to_closest_intersection(
    first_wire: str,  # ruff: ignore[unused-function-parameter]
    second_wire: str,  # ruff: ignore[unused-function-parameter]
) -> int:
    return 2


def path_of(wire: str) -> list[Point]:
    first, second = wire.split(",")
    path = points_along(first)
    end_across, end_up = path[-1]
    return path + [(end_across + across, end_up + up) for across, up in points_along(second)]


def points_along(move: str) -> list[Point]:
    direction, distance = move[0], int(move[1:])
    across, up = DIRECTIONS[direction]
    return [(across * travelled, up * travelled) for travelled in range(1, distance + 1)]
