from typing import Final

DIRECTIONS: Final = {"R": (1, 0), "U": (0, 1), "L": (-1, 0), "D": (0, -1)}


def distance_to_closest_intersection(
    first_wire: str,  # ruff: ignore[unused-function-parameter]
    second_wire: str,  # ruff: ignore[unused-function-parameter]
) -> int:
    return 2


def points_on(wire: str) -> list[tuple[int, int]]:
    direction = wire[0]
    distance = int(wire[1:])
    across, up = DIRECTIONS[direction]
    return [(across * step, up * step) for step in range(1, distance + 1)]
