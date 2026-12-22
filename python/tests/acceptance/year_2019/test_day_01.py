from typing import Final
lazy from collections.abc import Callable

import pytest

from year_2019 import day_01

EXAMPLE_INPUT: Final = "12\n1969\n100756\n"


@pytest.fixture
def answers(answers_from: Callable[[str, str], list[str]]) -> list[str]:
    return answers_from(day_01.__file__, EXAMPLE_INPUT)


def test_running_day_1_prints_the_total_fuel_for_its_input(answers: list[str]) -> None:
    assert answers[0] == "34239"


def test_running_day_1_then_prints_the_total_including_fuel_for_the_fuel(
    answers: list[str],
) -> None:
    assert answers[1:] == ["51314"]
