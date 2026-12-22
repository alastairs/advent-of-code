import sys


def masses_in(puzzle_input: str) -> list[int]:
    return [int(line) for line in puzzle_input.splitlines()]


def fuel_for(mass: int) -> int:
    return mass // 3 - 2


def fuel_to_launch(mass: int) -> int:
    fuel = fuel_for(mass)
    return fuel + fuel_to_launch(fuel) if fuel > 0 else 0


def total_fuel_for_modules(masses: list[int]) -> int:
    return sum(fuel_for(mass) for mass in masses)


def total_fuel_to_launch(masses: list[int]) -> int:  # ruff: ignore[unused-function-parameter]  # pyright: ignore[reportUnusedParameter]
    return 0


if __name__ == "__main__":
    print(total_fuel_for_modules(masses_in(sys.stdin.read())))  # ruff: ignore[print]
