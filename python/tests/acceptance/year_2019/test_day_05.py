from typing import Final
lazy from collections.abc import Callable

import pytest

from year_2019 import day_05

COMPARE_INPUT_TO_5: Final = (
    "3,21,1008,21,5,20,1005,20,22,107,5,21,20,1006,20,31,"
    "1106,0,36,98,0,0,1002,21,125,20,4,20,1105,1,46,104,"
    "999,1105,1,46,1101,1000,1,20,4,20,1105,1,46,98,99\n"
)


def test_running_day_5_prints_the_diagnostic_code_for_system_1(
    answers_from: Callable[[str, str], list[str]],
) -> None:
    assert answers_from(day_05.__file__, "3,0,4,0,99\n") == ["1"]


@pytest.mark.xfail(raises=AssertionError, reason="Day 5 part 2 is not finished")
def test_running_day_5_then_prints_the_diagnostic_code_for_system_5(
    answers_from: Callable[[str, str], list[str]],
) -> None:
    assert answers_from(day_05.__file__, COMPARE_INPUT_TO_5)[1:] == ["625"]
