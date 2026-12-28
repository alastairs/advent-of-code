lazy from collections.abc import Callable

import pytest

from year_2019 import day_08


@pytest.mark.xfail(raises=AssertionError, reason="Day 8 part 1 is not finished")
def test_running_day_8_prints_the_1_digits_times_the_2_digits_on_the_layer_with_fewest_0_digits(
    answers_from: Callable[[str, str], list[str]],
) -> None:
    image_data = (
        "1111111111111111111111111"
        "2222222222222222222222222"
        "2222222222222222222222222"
        "4444444444444444444444444"
        "5555555555555555555555555"
        "6666666666666666666666666"
        "7777777777777777777777777"
        "8888888888888888888888888"
        "9999999999999999999999999"
        "0000000000000000000000000"
        "1111111111111111111111111"
        "2222222222222222222222222"
        "\n"
    )
    assert answers_from(day_08.__file__, image_data) == ["1250"]
