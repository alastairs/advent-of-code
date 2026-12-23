lazy from collections.abc import Callable

from year_2019 import day_04


def test_running_day_4_prints_how_many_passwords_meet_the_criteria(
    answers_from: Callable[[str, str], list[str]],
) -> None:
    assert answers_from(day_04.__file__, "111111-111123\n") == ["11"]
