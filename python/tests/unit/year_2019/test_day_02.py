from typing import Final

import pytest

from year_2019.day_02 import noun_and_verb_for, output_of

HUNDRED_TIMES_NOUN_PLUS_VERB: Final = [1, 0, 0, 3, 2, 1, 13, 0, 1, 0, 2, 0, 99, 100] + [0] * 86


def test_the_output_is_the_value_left_at_position_0() -> None:
    assert output_of([1, 0, 0, 0, 99], noun=0, verb=0) == 2


def test_the_noun_and_verb_replace_positions_1_and_2_before_running() -> None:
    assert output_of([1, 0, 0, 0, 99, 5, 7], noun=5, verb=6) == 5 + 7


def test_the_search_finds_the_smallest_noun_and_verb() -> None:
    assert noun_and_verb_for(HUNDRED_TIMES_NOUN_PLUS_VERB, output=0) == (0, 0)


def test_the_search_tries_every_verb() -> None:
    assert noun_and_verb_for(HUNDRED_TIMES_NOUN_PLUS_VERB, output=99) == (0, 99)


def test_the_search_tries_every_noun_with_every_verb() -> None:
    assert noun_and_verb_for(HUNDRED_TIMES_NOUN_PLUS_VERB, output=9999) == (99, 99)


def test_an_output_that_no_noun_and_verb_give_is_reported() -> None:
    with pytest.raises(ValueError, match="No noun and verb output 10000"):
        _ = noun_and_verb_for(HUNDRED_TIMES_NOUN_PLUS_VERB, output=10_000)
