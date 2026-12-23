import sys
from typing import Final

type Point = tuple[int, int]
type Vector = tuple[int, int]

CENTRAL_PORT: Final[Point] = (0, 0)
VECTORS: Final[dict[str, Vector]] = {"R": (1, 0), "U": (0, 1), "L": (-1, 0), "D": (0, -1)}


def distance_to_closest_intersection(first_wire: str, second_wire: str) -> int:
    return min(
        _manhattan_distance_to(intersection)
        for intersection in _intersections_of(first_wire, second_wire)
    )


def _intersections_of(first_wire: str, second_wire: str) -> set[Point]:
    return (set(path_of(first_wire)) & set(path_of(second_wire))) - {CENTRAL_PORT}


def _manhattan_distance_to(point: Point) -> int:
    across, up = point
    return abs(across) + abs(up)


def path_of(wire: str) -> list[Point]:
    path: list[Point] = []
    end = CENTRAL_PORT
    for move in wire.split(","):
        path += _points_along(move, start=end)
        end = path[-1]
    return path


def _points_along(move: str, start: Point) -> list[Point]:
    direction, distance = move[0], int(move[1:])
    across, up = VECTORS[direction]
    start_across, start_up = start
    return [
        (start_across + across * travelled, start_up + up * travelled)
        for travelled in range(1, distance + 1)
    ]


def fewest_steps_to_an_intersection(first_wire: str, second_wire: str) -> int:
    return min(
        steps_to(intersection, first_wire) + steps_to(intersection, second_wire)
        for intersection in _intersections_of(first_wire, second_wire)
    )


def steps_to(point: Point, wire: str) -> int:
    return path_of(wire).index(point) + 1


if __name__ == "__main__":
    first, second = sys.stdin.read().splitlines()
    print(distance_to_closest_intersection(first, second))  # ruff: ignore[print]
    print(fewest_steps_to_an_intersection(first, second))  # ruff: ignore[print]
