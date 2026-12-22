import sys
lazy from collections.abc import Callable


def masses_in(puzzle_input: str) -> list[int]:
    return [int(line) for line in puzzle_input.splitlines()]


def fuel_for(mass: int) -> int:
    return mass // 3 - 2


def fuel_to_launch(mass: int) -> int:
    fuel = fuel_for(mass)
    return fuel + fuel_to_launch(fuel) if fuel > 0 else 0


def total_fuel_for_modules(masses: list[int]) -> int:
    return total(fuel_for, masses)


def total_fuel_to_launch(masses: list[int]) -> int:
    return total(fuel_to_launch, masses)


def total(fuel_rule: Callable[[int], int], masses: list[int]) -> int:
    return sum(fuel_rule(mass) for mass in masses)


if __name__ == "__main__":
    module_masses = masses_in(sys.stdin.read())
    print(total_fuel_for_modules(module_masses))  # ruff: ignore[print]
    print(total_fuel_to_launch(module_masses))  # ruff: ignore[print]
