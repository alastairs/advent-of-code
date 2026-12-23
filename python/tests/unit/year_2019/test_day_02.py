from typing import Final

import pytest

from support.timing import SUPER_LINEAR_SLOWDOWN, slowdown_from_tenfold_input
from year_2019.day_02 import noun_and_verb_for, output_of, program_in
from year_2019.intcode import final_state_of

HUNDRED_TIMES_NOUN_PLUS_VERB: Final = [1, 0, 0, 3, 2, 1, 13, 0, 1, 0, 2, 0, 99, 100] + [0] * 86


def test_a_puzzle_input_of_one_number_is_a_program_of_one_number() -> None:
    assert program_in(puzzle_input="99\n") == [99]


def test_a_puzzle_input_of_many_numbers_is_read_in_order() -> None:
    assert program_in(puzzle_input="1,0,99\n") == [1, 0, 99]


@pytest.mark.parametrize(("puzzle_input", "bad_text"), [("", "''"), ("1,two,99\n", "'two'")])
def test_missing_or_bad_numbers_are_reported(puzzle_input: str, bad_text: str) -> None:
    with pytest.raises(ValueError, match=bad_text):
        _ = program_in(puzzle_input)


def test_time_to_read_lots_of_numbers_grows_in_step_with_their_number() -> None:
    def read_then_halt(numbers: str) -> list[int]:
        return program_in(f"{numbers}99\n")

    assert slowdown_from_tenfold_input(read_then_halt, "1,") < SUPER_LINEAR_SLOWDOWN


def test_a_program_that_only_halts_is_left_unchanged() -> None:
    assert final_state_of([99]) == [99]


def test_opcode_1_adds_the_values_at_two_positions() -> None:
    assert final_state_of([1, 0, 0, 0, 99]) == [2, 0, 0, 0, 99]


def test_opcode_2_multiplies_the_values_at_two_positions() -> None:
    assert final_state_of([2, 3, 0, 3, 99]) == [2, 3, 0, 6, 99]


def test_many_instructions_run_in_turn_including_ones_changed_by_earlier_instructions() -> None:
    assert final_state_of([1, 1, 1, 4, 99, 5, 6, 0, 99]) == [30, 1, 1, 4, 2, 5, 6, 0, 99]


def test_a_missing_input_is_reported_with_its_position() -> None:
    with pytest.raises(ValueError, match="No input for opcode 3 at position 4"):
        _ = final_state_of([1, 0, 0, 0, 3, 0, 0, 0, 99])


def test_running_a_program_leaves_the_original_unchanged() -> None:
    program = [1, 0, 0, 0, 99]

    _ = final_state_of(program)

    assert program == [1, 0, 0, 0, 99]


def test_time_to_run_lots_of_instructions_grows_in_step_with_their_number() -> None:
    def run_then_halt(instructions: list[int]) -> list[int]:
        return final_state_of([*instructions, 99])

    assert slowdown_from_tenfold_input(run_then_halt, [1, 2, 2, 0]) < SUPER_LINEAR_SLOWDOWN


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
