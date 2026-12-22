from typing import Final
lazy from collections.abc import Callable

import pytest

from year_2019 import day_02

EXAMPLE_INPUT: Final = "1,0,0,3,2,1,17,0,1,0,2,0,1,0,18,0,99,100,19684177" + ",0" * 81 + "\n"


@pytest.fixture
def answers(answers_from: Callable[[str, str], list[str]]) -> list[str]:
    return answers_from(day_02.__file__, EXAMPLE_INPUT)


def test_running_day_2_prints_the_output_for_noun_12_and_verb_2(answers: list[str]) -> None:
    assert answers[:1] == ["19685379"]


@pytest.mark.xfail(raises=AssertionError, reason="Day 2 part 2 is not finished")
def test_running_day_2_then_prints_the_noun_and_verb_that_output_19690720(
    answers: list[str],
) -> None:
    assert answers[1:] == ["6543"]
