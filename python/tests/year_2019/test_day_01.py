from timeit import repeat
lazy from collections.abc import Callable

import pytest

from year_2019.day_01 import fuel_to_launch, masses_in, total_fuel_to_launch


def test_an_empty_puzzle_input_has_no_masses() -> None:
    assert masses_in(puzzle_input="") == []


def test_a_puzzle_input_of_one_line_has_one_mass() -> None:
    assert masses_in(puzzle_input="1969\n") == [1969]


def test_a_puzzle_input_of_many_lines_has_a_mass_for_each_in_order() -> None:
    assert masses_in(puzzle_input="12\n1969\n100756\n") == [12, 1969, 100756]


def test_time_to_read_lots_of_lines_grows_in_step_with_their_number() -> None:
    assert slowdown_from_tenfold_input(fastest_time_to_read) < 30


def fastest_time_to_read(lines: int) -> float:
    puzzle_input = "1969\n" * lines

    def read_the_masses() -> list[int]:
        return masses_in(puzzle_input)

    return fastest_time_to(read_the_masses)


@pytest.mark.parametrize(("mass", "expected_fuel"), [(12, 2), (1969, 654)])
def test_fuel_is_a_third_of_the_mass_rounded_down_less_2(mass: int, expected_fuel: int) -> None:
    assert fuel_to_launch(mass) == expected_fuel


def test_no_modules_require_no_fuel() -> None:
    assert total_fuel_to_launch(masses=[]) == 0


def test_one_module_requires_only_its_own_fuel() -> None:
    assert total_fuel_to_launch(masses=[1969]) == fuel_to_launch(1969)


def test_many_modules_require_the_sum_of_their_fuel() -> None:
    assert total_fuel_to_launch(masses=[12, 1969, 100756]) == (
        fuel_to_launch(12) + fuel_to_launch(1969) + fuel_to_launch(100756)
    )


def test_time_for_lots_of_modules_grows_in_step_with_their_number() -> None:
    assert slowdown_from_tenfold_input(fastest_time_to_total) < 30


def fastest_time_to_total(modules: int) -> float:
    masses = [1969] * modules

    def total_the_fuel() -> int:
        return total_fuel_to_launch(masses)

    return fastest_time_to(total_the_fuel)


def slowdown_from_tenfold_input(fastest_time_for: Callable[[int], float]) -> float:
    return fastest_time_for(1_000) / fastest_time_for(100)


def fastest_time_to(action: Callable[[], object]) -> float:
    timings = repeat(action, number=10, repeat=5)
    return min(timings)
