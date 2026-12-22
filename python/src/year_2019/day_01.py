import sys


def masses_in(puzzle_input: str) -> list[int]:
    return [int(line) for line in puzzle_input.splitlines()]


def fuel_for_module(mass: int) -> int:
    return mass // 3 - 2


def fuel_to_launch(mass: int) -> int:  # ruff: ignore[unused-function-parameter]  # pyright: ignore[reportUnusedParameter]
    return 0


def total_fuel_for_modules(masses: list[int]) -> int:
    return sum(fuel_for_module(mass) for mass in masses)


if __name__ == "__main__":
    print(total_fuel_for_modules(masses_in(sys.stdin.read())))  # ruff: ignore[print]
