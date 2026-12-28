lazy from collections.abc import Callable

import pytest

from year_2019 import day_08


@pytest.fixture
def answers(answers_from: Callable[[str, str], list[str]]) -> list[str]:
    image_data = (
        "0000000000002222222222222"
        "0000000000002222222222222"
        "0000000000002222222222222"
        "2222222222222222222222222"
        "2222222222222222222222222"
        "2222222222222222222222222"
        "1111111111111111111111111"
        "1111111111111111111111111"
        "1111111111111111111111111"
        "2222222222222222222222222"
        "2222222222222222222222222"
        "2222222222222222222222222"
        "0000000000002222222222222"
        "0000000000002222222222222"
        "0000000000002222222222222"
        "1111111111112222222222222"
        "1111111111112222222222222"
        "1111111111112222222222222"
        "0000000000000000000000000"
        "0000000000000000000000000"
        "0000000000000000000000000"
        "0000000000000000000000000"
        "0000000000000000000000000"
        "0000000000000000000000000"
        "\n"
    )
    return answers_from(day_08.__file__, image_data)


def test_running_day_8_prints_the_1_digits_times_the_2_digits_on_the_layer_with_fewest_0_digits(
    answers: list[str],
) -> None:
    assert answers[:1] == ["5625"]


@pytest.mark.xfail(raises=AssertionError, reason="Day 8 part 2 is not finished")
def test_running_day_8_then_prints_the_decoded_image(answers: list[str]) -> None:
    assert answers[1:] == [
        "            #############",
        "            #############",
        "            #############",
        "############             ",
        "############             ",
        "############             ",
    ]
