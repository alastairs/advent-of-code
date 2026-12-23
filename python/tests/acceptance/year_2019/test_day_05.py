lazy from collections.abc import Callable

import pytest

from year_2019 import day_05


@pytest.mark.xfail(raises=AssertionError, reason="Day 5 part 1 is not finished")
def test_running_day_5_prints_the_diagnostic_code_for_system_1(
    answers_from: Callable[[str, str], list[str]],
) -> None:
    assert answers_from(day_05.__file__, "3,0,4,0,99\n") == ["1"]
