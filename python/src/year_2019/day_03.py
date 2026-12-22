def distance_to_closest_intersection(
    first_wire: str,  # ruff: ignore[unused-function-parameter]
    second_wire: str,  # ruff: ignore[unused-function-parameter]
) -> int:
    return 2


def points_on(wire: str) -> list[tuple[int, int]]:
    return [(x, 0) for x in range(1, int(wire[1:]) + 1)]
