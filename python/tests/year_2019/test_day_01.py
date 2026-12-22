from functools import partial
from io import StringIO
from runpy import run_path
from timeit import repeat
from typing import Final
lazy from collections.abc import Callable

import pytest

from year_2019 import day_01
from year_2019.day_01 import (
    fuel_for,
    fuel_to_launch,
    masses_in,
    total_fuel_for_modules,
    total_fuel_to_launch,
)

EXAMPLE_INPUT: Final = "12\n1969\n100756\n"
EXAMPLE_MASSES: Final = [12, 1969, 100756]
SUPER_LINEAR_SLOWDOWN: Final = 30


def test_an_empty_puzzle_input_has_no_masses() -> None:
    assert masses_in(puzzle_input="") == []


def test_a_puzzle_input_of_one_line_has_one_mass() -> None:
    assert masses_in(puzzle_input="1969\n") == [1969]


def test_a_puzzle_input_of_many_lines_has_a_mass_for_each_in_order() -> None:
    assert masses_in(EXAMPLE_INPUT) == EXAMPLE_MASSES


def test_a_line_that_is_not_a_number_is_reported() -> None:
    with pytest.raises(ValueError, match="twelve"):
        _ = masses_in(puzzle_input="1969\ntwelve\n100756\n")


def test_time_to_read_lots_of_lines_grows_in_step_with_their_number() -> None:
    assert slowdown_from_tenfold_input(masses_in, "1969\n") < SUPER_LINEAR_SLOWDOWN


@pytest.mark.parametrize(("mass", "expected_fuel"), [(12, 2), (1969, 654)])
def test_fuel_is_a_third_of_the_mass_rounded_down_less_2(mass: int, expected_fuel: int) -> None:
    assert fuel_for(mass) == expected_fuel


def test_a_mass_too_small_to_need_fuel_requires_none() -> None:
    assert fuel_to_launch(mass=2) == 0


def test_fuel_too_light_to_need_its_own_fuel_adds_nothing() -> None:
    assert fuel_to_launch(mass=14) == 2


def test_fuel_needs_its_own_fuel_until_none_is_needed() -> None:
    assert fuel_to_launch(mass=1969) == fuel_for(1969) + 216 + 70 + 21 + 5


def test_no_modules_require_no_fuel() -> None:
    assert total_fuel_for_modules(masses=[]) == 0


def test_one_module_requires_only_its_own_fuel() -> None:
    assert total_fuel_for_modules(masses=[1969]) == fuel_for(1969)


def test_many_modules_require_the_sum_of_their_fuel() -> None:
    first, second, third = EXAMPLE_MASSES

    assert total_fuel_for_modules(EXAMPLE_MASSES) == (
        fuel_for(first) + fuel_for(second) + fuel_for(third)
    )


def test_time_for_lots_of_modules_grows_in_step_with_their_number() -> None:
    assert slowdown_from_tenfold_input(total_fuel_for_modules, [1969]) < SUPER_LINEAR_SLOWDOWN


def test_launching_no_modules_requires_no_fuel() -> None:
    assert total_fuel_to_launch(masses=[]) == 0


def test_launching_one_module_requires_only_the_fuel_to_launch_it() -> None:
    assert total_fuel_to_launch(masses=[1969]) == fuel_to_launch(1969)


def test_launching_many_modules_requires_the_sum_of_the_fuel_to_launch_each() -> None:
    first, second, third = EXAMPLE_MASSES

    assert total_fuel_to_launch(EXAMPLE_MASSES) == (
        fuel_to_launch(first) + fuel_to_launch(second) + fuel_to_launch(third)
    )


def test_running_day_1_prints_the_total_fuel_for_its_input(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr("sys.stdin", StringIO(EXAMPLE_INPUT))

    _ = run_path(day_01.__file__, run_name="__main__")

    assert capsys.readouterr().out.splitlines()[0] == "34239"


@pytest.mark.xfail(raises=AssertionError, reason="Part 2 is not finished")
def test_running_day_1_then_prints_the_total_including_fuel_for_the_fuel(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr("sys.stdin", StringIO(EXAMPLE_INPUT))

    _ = run_path(day_01.__file__, run_name="__main__")

    assert capsys.readouterr().out.splitlines()[1:] == ["51314"]


def slowdown_from_tenfold_input[Items: (str, list[int])](
    process: Callable[[Items], object], one_item: Items
) -> float:
    def fastest_time_for(count: int) -> float:
        return fastest_time_to(partial(process, one_item * count))

    return fastest_time_for(1_000) / fastest_time_for(100)


def fastest_time_to(action: Callable[[], object]) -> float:
    timings = repeat(action, number=10, repeat=5)
    return min(timings)
