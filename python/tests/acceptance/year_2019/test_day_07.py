lazy from collections.abc import Callable

import pytest

from year_2019 import day_07


def test_running_day_7_prints_the_highest_signal_that_can_be_sent_to_the_thrusters(
    answers_from: Callable[[str, str], list[str]],
) -> None:
    program = "3,15,3,16,1002,16,10,16,1,16,15,15,4,15,99,0,0\n"
    assert answers_from(day_07.__file__, program) == ["43210"]


@pytest.mark.xfail(raises=AssertionError, reason="Day 7 part 2 is not finished")
def test_running_day_7_then_prints_the_highest_signal_from_a_feedback_loop(
    answers_from: Callable[[str, str], list[str]],
) -> None:
    program = (
        "3,29,1007,29,5,31,3,30,1002,30,10,30,1,30,29,30,"
        "4,30,1005,31,28,1101,0,1,31,1106,0,6,99,0,0,0\n"
    )
    assert answers_from(day_07.__file__, program)[1:] == ["9876598765"]
