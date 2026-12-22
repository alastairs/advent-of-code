lazy from collections.abc import Callable

import pytest

from year_2019 import day_03


@pytest.fixture
def answers(answers_from: Callable[[str, str], list[str]]) -> list[str]:
    return answers_from(day_03.__file__, "R8,U5,L5,D3\nU7,R6,D4,L4\n")


@pytest.mark.xfail(raises=AssertionError, reason="Day 3 part 1 is not finished")
def test_running_day_3_prints_the_distance_to_the_closest_intersection(answers: list[str]) -> None:
    assert answers == ["6"]
