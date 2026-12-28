from typing import Final

import pytest

from support.timing import SUPER_LINEAR_SLOWDOWN, slowdown_from_tenfold_input
from year_2019.day_01 import (
    read_masses,
    total_fuel_for_modules,
    total_fuel_to_launch,
)

EXAMPLE_INPUT: Final = "12\n1969\n100756\n"
EXAMPLE_MASSES: Final = [12, 1969, 100756]


def test_an_empty_puzzle_input_has_no_masses() -> None:
    assert read_masses(puzzle_input="") == []


def test_a_puzzle_input_of_one_line_has_one_mass() -> None:
    assert read_masses(puzzle_input="1969\n") == [1969]


def test_a_puzzle_input_of_many_lines_has_a_mass_for_each_in_order() -> None:
    assert read_masses(EXAMPLE_INPUT) == EXAMPLE_MASSES


def test_a_line_that_is_not_a_number_is_reported() -> None:
    with pytest.raises(ValueError, match="twelve"):
        _ = read_masses(puzzle_input="1969\ntwelve\n100756\n")


def test_time_to_read_lots_of_lines_grows_in_step_with_their_number() -> None:
    assert slowdown_from_tenfold_input(read_masses, "1969\n") < SUPER_LINEAR_SLOWDOWN


def test_no_modules_require_no_fuel() -> None:
    assert total_fuel_for_modules(masses=[]) == 0


@pytest.mark.parametrize(
    ("mass", "expected_fuel"),
    [
        (12, 2),
        (1969, 654),
    ],
)
def test_one_module_requires_a_third_of_its_mass_rounded_down_less_2(
    mass: int, expected_fuel: int
) -> None:
    assert total_fuel_for_modules([mass]) == expected_fuel


def test_many_modules_require_the_sum_of_their_fuel() -> None:
    first, second, third = EXAMPLE_MASSES

    assert total_fuel_for_modules(EXAMPLE_MASSES) == (
        total_fuel_for_modules([first])
        + total_fuel_for_modules([second])
        + total_fuel_for_modules([third])
    )


def test_time_for_lots_of_modules_grows_in_step_with_their_number() -> None:
    assert slowdown_from_tenfold_input(total_fuel_for_modules, [1969]) < SUPER_LINEAR_SLOWDOWN


def test_launching_no_modules_requires_no_fuel() -> None:
    assert total_fuel_to_launch(masses=[]) == 0


def test_a_mass_too_small_to_need_fuel_requires_none() -> None:
    assert total_fuel_to_launch(masses=[2]) == 0


def test_fuel_too_light_to_need_its_own_fuel_adds_nothing() -> None:
    assert total_fuel_to_launch(masses=[14]) == 2


def test_fuel_needs_its_own_fuel_until_none_is_needed() -> None:
    assert total_fuel_to_launch(masses=[1969]) == (
        total_fuel_for_modules([1969]) + 216 + 70 + 21 + 5
    )


def test_time_to_launch_lots_of_modules_grows_in_step_with_their_number() -> None:
    assert slowdown_from_tenfold_input(total_fuel_to_launch, [1969]) < SUPER_LINEAR_SLOWDOWN
