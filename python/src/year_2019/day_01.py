import sys
lazy from collections.abc import Callable


def read_masses(puzzle_input: str) -> list[int]:
    return [int(line) for line in puzzle_input.splitlines()]


def _fuel_for(mass: int) -> int:
    return mass // 3 - 2


def _fuel_to_launch(mass: int) -> int:
    fuel = _fuel_for(mass)
    return fuel + _fuel_to_launch(fuel) if fuel > 0 else 0


def total_fuel_for_modules(masses: list[int]) -> int:
    return _total(_fuel_for, masses)


def total_fuel_to_launch(masses: list[int]) -> int:
    return _total(_fuel_to_launch, masses)


def _total(fuel_rule: Callable[[int], int], masses: list[int]) -> int:
    return sum(fuel_rule(mass) for mass in masses)


if __name__ == "__main__":
    module_masses = read_masses(sys.stdin.read())
    print(total_fuel_for_modules(module_masses))  # ruff: ignore[print]
    print(total_fuel_to_launch(module_masses))  # ruff: ignore[print]
