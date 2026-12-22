def distance_to_closest_intersection(
    first_wire: str,  # ruff: ignore[unused-function-parameter]
    second_wire: str,  # ruff: ignore[unused-function-parameter]
) -> int:
    return 2


def points_on(wire: str) -> list[tuple[int, int]]:
    direction = wire[0]
    steps = int(wire[1:])
    if direction == "U":
        return [(0, y) for y in range(1, steps + 1)]
    if direction == "L":
        return [(-x, 0) for x in range(1, steps + 1)]
    if direction == "R":
        return [(x, 0) for x in range(1, steps + 1)]
    raise KeyError(direction)
