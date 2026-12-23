from typing import Final

import pytest

from year_2019.day_02 import ADD, HALT, MULT
from year_2019.day_05 import IN, outputs_of

OUT: Final = 4


def test_a_program_that_only_halts_outputs_nothing() -> None:
    assert outputs_of([HALT], program_input=1) == []


@pytest.mark.parametrize(("program", "output"), [([OUT, 3, HALT, 50], 50), ([OUT, 0, HALT], OUT)])
def test_opcode_4_outputs_the_value_at_an_address(program: list[int], output: int) -> None:
    assert outputs_of(program, program_input=1) == [output]


def test_many_instructions_run_in_turn() -> None:
    assert outputs_of([OUT, 7, OUT, 8, OUT, 9, HALT, 50, 60, 70], program_input=1) == [50, 60, 70]


@pytest.mark.parametrize("opcode", [pytest.param(ADD, id="ADD"), pytest.param(MULT, id="MULT")])
def test_the_program_moves_on_by_the_number_of_values_in_each_instruction(opcode: int) -> None:
    assert outputs_of([opcode, 0, 0, 0, OUT, 7, HALT, 50], program_input=1) == [50]


def test_opcode_1_adds_the_values_at_two_addresses() -> None:
    assert outputs_of([ADD, 7, 8, 9, OUT, 9, HALT, 20, 30, 0], program_input=1) == [20 + 30]


def test_opcode_2_multiplies_the_values_at_two_addresses() -> None:
    assert outputs_of([MULT, 7, 8, 9, OUT, 9, HALT, 20, 30, 0], program_input=1) == [20 * 30]


@pytest.mark.parametrize(
    ("program", "program_input"), [([IN, 0, OUT, 0, HALT], 1), ([IN, 5, OUT, 5, HALT, 0], 50)]
)
def test_opcode_3_saves_the_input_to_an_address(program: list[int], program_input: int) -> None:
    assert outputs_of(program, program_input) == [program_input]


def test_running_a_program_leaves_the_original_unchanged() -> None:
    program = [IN, 0, HALT]

    _ = outputs_of(program, program_input=1)

    assert program == [IN, 0, HALT]


def test_an_unknown_opcode_is_reported_with_its_position() -> None:
    with pytest.raises(ValueError, match="Unknown opcode 98 at position 2"):
        _ = outputs_of([OUT, 0, 98, 0, HALT], program_input=1)
