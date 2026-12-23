lazy from collections.abc import Callable

import pytest

from year_2019 import day_04


@pytest.fixture
def answers(answers_from: Callable[[str, str], list[str]]) -> list[str]:
    return answers_from(day_04.__file__, "111111-111123\n")


def test_running_day_4_prints_how_many_passwords_meet_the_criteria(
    answers: list[str],
) -> None:
    assert answers[:1] == ["11"]


def test_running_day_4_then_prints_how_many_passwords_meet_all_of_the_criteria(
    answers: list[str],
) -> None:
    assert answers[1:] == ["1"]
