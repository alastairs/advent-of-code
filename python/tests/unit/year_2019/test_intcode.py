from functools import partial
from typing import Final

import pytest

from support.intcode import outputs_of
from support.timing import SUPER_LINEAR_SLOWDOWN, slowdown_from_tenfold_input
from year_2019.intcode import (
    ADD,
    EQ,
    HALT,
    IN,
    JNZ,
    JZ,
    LT,
    MULT,
    OUT,
    Computer,
    read_program,
)
lazy from year_2019.intcode import Program

FIRST_IMMEDIATE: Final = partial(pytest.param, 100, id="first")
SECOND_IMMEDIATE: Final = partial(pytest.param, 1000, id="second")
BOTH_IMMEDIATE: Final = partial(pytest.param, 1100, id="both")


def test_a_puzzle_input_of_one_number_is_a_program_of_one_number() -> None:
    assert read_program(puzzle_input="99\n") == [99]


def test_a_puzzle_input_of_many_numbers_is_read_in_order() -> None:
    assert read_program(puzzle_input="1,0,99\n") == [1, 0, 99]


@pytest.mark.parametrize(
    ("puzzle_input", "bad_text"),
    [
        ("", "''"),
        ("1,two,99\n", "'two'"),
    ],
)
def test_missing_or_bad_numbers_are_reported(puzzle_input: str, bad_text: str) -> None:
    with pytest.raises(ValueError, match=bad_text):
        _ = read_program(puzzle_input)


def test_time_to_read_lots_of_numbers_grows_in_step_with_their_number() -> None:
    def read_then_halt(numbers: str) -> list[int]:
        return read_program(f"{numbers}99\n")

    assert slowdown_from_tenfold_input(read_then_halt, "1,") < SUPER_LINEAR_SLOWDOWN


@pytest.mark.parametrize(
    "opcode",
    [
        pytest.param(ADD, id="ADD"),
        pytest.param(MULT, id="MULT"),
        pytest.param(EQ, id="EQ"),
        pytest.param(LT, id="LT"),
    ],
)
def test_the_program_moves_on_by_the_number_of_values_in_each_instruction(opcode: int) -> None:
    assert outputs_of([opcode, 0, 0, 0, OUT, 7, HALT, 50]) == [50]


def test_running_a_program_leaves_the_original_unchanged() -> None:
    program = [IN, 0, HALT]

    _ = outputs_of(program, inputs=[1])

    assert program == [IN, 0, HALT]


def test_running_a_program_leaves_its_inputs_unchanged() -> None:
    inputs = [50]

    _ = outputs_of([IN, 0, HALT], inputs)

    assert inputs == [50]


def test_an_unknown_opcode_is_reported_with_its_position() -> None:
    with pytest.raises(ValueError, match="Unknown opcode 98 at position 2"):
        _ = outputs_of([OUT, 0, 98])


def test_many_instructions_run_in_turn_including_ones_changed_by_earlier_instructions() -> None:
    assert outputs_of([ADD, 1, 1, 4, HALT, 5, 6, 0, OUT, 0, HALT]) == [5 * 6]


def test_time_to_run_lots_of_instructions_grows_in_step_with_their_number() -> None:
    def run_then_halt(instructions: list[int]) -> list[int]:
        return outputs_of([*instructions, HALT])

    assert slowdown_from_tenfold_input(run_then_halt, [ADD, 2, 2, 0]) < SUPER_LINEAR_SLOWDOWN


@pytest.mark.parametrize(
    ("program", "program_input", "output"),
    [
        pytest.param([IN, 3, OUT, 0, HALT, 50], 5, 50, id="OUT"),
        pytest.param([ADD, 0, 0, 5, IN, 0, OUT, 2, HALT], 7, 7, id="IN"),
        pytest.param([IN, 3, ADD, 0, 10, 9, OUT, 9, HALT, 0, 20, 30], 11, 20 + 30, id="ADD"),
    ],
)
def test_instructions_can_change_the_parameters_of_later_instructions(
    program: list[int], program_input: int, output: int
) -> None:
    assert outputs_of(program, [program_input]) == [output]


def test_the_last_two_digits_of_an_instruction_are_its_opcode() -> None:
    assert outputs_of([101, 0, 0, 0, OUT, 7, HALT, 50]) == [50]


@pytest.mark.parametrize(
    ("modes", "first", "second"),
    [
        # Position 7 holds 8 and position 8 holds 7, so every row uses "7 and 8".
        FIRST_IMMEDIATE(7, 7),
        SECOND_IMMEDIATE(8, 8),
        BOTH_IMMEDIATE(7, 8),
    ],
)
@pytest.mark.parametrize(
    ("opcode", "output"),
    [
        pytest.param(ADD, 7 + 8, id="ADD"),
        pytest.param(MULT, 7 * 8, id="MULT"),
        pytest.param(LT, 1, id="LT"),
        pytest.param(EQ, 0, id="EQ"),
    ],
)
def test_a_calculation_uses_a_parameter_in_immediate_mode_as_the_value_itself(
    opcode: int, output: int, modes: int, first: int, second: int
) -> None:
    program = [modes + opcode, first, second, 9, OUT, 9, HALT, 8, 7, 0]
    assert outputs_of(program) == [output]


def test_values_can_be_negative() -> None:
    assert outputs_of([1101, 100, -1, 7, OUT, 7, HALT, 0]) == [100 + -1]


@pytest.mark.parametrize(
    "program",
    [
        pytest.param([EQ, 8, 9, 7, OUT, 7, HALT, 0, 30, 30], id="EQ"),
        pytest.param([LT, 8, 9, 7, OUT, 7, HALT, 0, 20, 30], id="LT"),
    ],
)
def test_a_comparison_stores_its_result_in_the_position_given_by_the_third_parameter(
    program: Program,
) -> None:
    assert outputs_of(program) == [1]


def test_the_result_of_a_comparison_is_output_as_a_number() -> None:
    assert str(outputs_of([1108, 5, 5, 7, OUT, 7, HALT, 0])) == "[1]"


class TestArithmetic:
    def test_adds_the_values_at_two_addresses(self) -> None:
        assert outputs_of([ADD, 7, 8, 9, OUT, 9, HALT, 20, 30, 0]) == [20 + 30]

    def test_multiplies_the_values_at_two_addresses(self) -> None:
        assert outputs_of([MULT, 7, 8, 9, OUT, 9, HALT, 20, 30, 0]) == [20 * 30]


class TestInput:
    def test_saves_the_input_to_an_address(self) -> None:
        assert outputs_of([IN, 5, OUT, 5, HALT, 0], inputs=[50]) == [50]

    def test_many_inputs_are_saved_in_turn(self) -> None:
        program = [IN, 13, IN, 14, IN, 15, OUT, 13, OUT, 14, OUT, 15, HALT, 0, 0, 0]
        assert outputs_of(program, [50, 60, 70]) == [50, 60, 70]

    def test_time_to_read_lots_of_inputs_grows_in_step_with_their_number(self) -> None:
        def read_all(inputs: list[int]) -> list[int]:
            return outputs_of([*[IN, 0] * len(inputs), HALT], inputs)

        assert slowdown_from_tenfold_input(read_all, [50] * 30) < SUPER_LINEAR_SLOWDOWN


class TestWaitingForInput:
    def test_waits_for_an_input_that_has_not_arrived(self) -> None:
        assert outputs_of([IN, 7, IN, 7, OUT, 7, HALT, 0], inputs=[50]) == []

    def test_has_already_given_its_earlier_output(self) -> None:
        assert outputs_of([OUT, 7, IN, 7, OUT, 7, HALT, 50]) == [50]

    def test_saves_its_next_input_when_it_arrives(self) -> None:
        computer = Computer.start([IN, 5, OUT, 5, HALT, 0])
        computer.receive(50)
        assert computer.outputs == [50]

    def test_carries_on_from_the_instruction_it_was_waiting_at(self) -> None:
        computer = Computer.start([OUT, 7, IN, 8, OUT, 8, HALT, 50, 0])
        computer.receive(60)
        assert computer.outputs == [50, 60]

    def test_still_has_the_values_it_saved_before_it_stopped(self) -> None:
        computer = Computer.start([ADD, 9, 10, 11, IN, 12, OUT, 11, HALT, 20, 30, 0, 0])
        computer.receive(60)
        assert computer.outputs == [20 + 30]

    def test_can_wait_more_than_once(self) -> None:
        computer = Computer.start([IN, 13, OUT, 13, IN, 13, OUT, 13, IN, 13, OUT, 13, HALT, 0])
        computer.receive(50)
        computer.receive(60)
        computer.receive(70)
        assert computer.outputs == [50, 60, 70]


class TestHalting:
    def test_has_halted_when_it_reaches_its_halt_instruction(self) -> None:
        assert Computer.start([HALT]).has_halted

    def test_has_not_halted_while_it_is_waiting_for_an_input(self) -> None:
        assert not Computer.start([IN, 3, HALT, 0]).has_halted

    def test_ignores_any_more_inputs_once_it_has_halted(self) -> None:
        computer = Computer.start([OUT, 6, HALT, OUT, 6, HALT, 50])
        computer.receive(60)
        assert computer.outputs == [50]


class TestOutput:
    def test_a_program_that_only_halts_outputs_nothing(self) -> None:
        assert outputs_of([HALT]) == []

    def test_outputs_the_value_at_an_address(self) -> None:
        assert outputs_of([OUT, 3, HALT, 50]) == [50]

    def test_outputs_a_value_given_in_immediate_mode(self) -> None:
        assert outputs_of([104, 3, HALT, 50]) == [3]

    def test_many_values_are_output_in_turn(self) -> None:
        assert outputs_of([OUT, 7, OUT, 8, OUT, 9, HALT, 50, 60, 70]) == [50, 60, 70]


class TestEquals:
    def test_stores_1_if_the_first_parameter_is_equal_to_the_second(self) -> None:
        assert outputs_of([IN, 9, EQ, 9, 10, 9, OUT, 9, HALT, -1, 8], inputs=[8]) == [1]

    @pytest.mark.parametrize(
        "program",
        [
            pytest.param([IN, 9, EQ, 9, 10, 9, OUT, 9, HALT, -1, 8], id="smaller first"),
            pytest.param([IN, 9, EQ, 10, 9, 9, OUT, 9, HALT, -1, 8], id="greater first"),
        ],
    )
    def test_stores_0_if_the_first_parameter_is_not_equal_to_the_second(
        self, program: Program
    ) -> None:
        assert outputs_of(program, inputs=[7]) == [0]


class TestLessThan:
    def test_stores_1_if_the_first_parameter_is_less_than_the_second(self) -> None:
        assert outputs_of([IN, 9, LT, 9, 10, 9, OUT, 9, HALT, -1, 8], inputs=[7]) == [1]

    @pytest.mark.parametrize(
        "program_input",
        [
            pytest.param(8, id="equal"),
            pytest.param(9, id="greater"),
        ],
    )
    def test_stores_0_if_the_first_parameter_is_not_less_than_the_second(
        self, program_input: int
    ) -> None:
        program = [IN, 9, LT, 9, 10, 9, OUT, 9, HALT, -1, 8]
        assert outputs_of(program, [program_input]) == [0]


@pytest.mark.parametrize(
    "opcode",
    [
        pytest.param(JNZ, id="JNZ"),
        pytest.param(JZ, id="JZ"),
    ],
)
def test_the_program_carries_on_after_each_jump_instruction(opcode: int) -> None:
    assert outputs_of([opcode, 0, 7, OUT, 6, HALT, 50, 3]) == [50]


class TestJumpIfNotZero:
    def test_jumps_to_its_second_parameter_if_its_first_is_not_0(self) -> None:
        assert outputs_of([JNZ, 8, 9, OUT, 10, OUT, 11, HALT, 2, 5, 20, 30]) == [30]

    def test_does_nothing_if_its_first_parameter_is_0(self) -> None:
        assert outputs_of([JNZ, 8, 9, OUT, 10, OUT, 11, HALT, 0, 5, 20, 30]) == [20, 30]

    @pytest.mark.parametrize(
        ("modes", "first", "second"),
        [
            # Position 9 holds 6 and position 11 holds 10, so every row uses "10 and 6".
            FIRST_IMMEDIATE(10, 9),
            SECOND_IMMEDIATE(11, 6),
            BOTH_IMMEDIATE(10, 6),
        ],
    )
    def test_uses_a_parameter_in_immediate_mode_as_the_value_itself(
        self, modes: int, first: int, second: int
    ) -> None:
        program = [modes + JNZ, first, second, HALT, OUT, 12, OUT, 13, HALT, 6, 0, 10, 20, 30]
        assert outputs_of(program) == [30]


class TestJumpIfZero:
    def test_jumps_to_its_second_parameter_if_its_first_is_0(self) -> None:
        assert outputs_of([JZ, 8, 9, OUT, 10, OUT, 11, HALT, 0, 5, 20, 30]) == [30]

    def test_does_nothing_if_its_first_parameter_is_not_0(self) -> None:
        assert outputs_of([JZ, 8, 9, OUT, 10, OUT, 11, HALT, 2, 5, 20, 30]) == [20, 30]

    @pytest.mark.parametrize(
        ("modes", "first", "second"),
        [
            # Position 9 holds 6 and position 10 holds 0, so every row uses "0 and 6".
            FIRST_IMMEDIATE(0, 9),
            SECOND_IMMEDIATE(10, 6),
            BOTH_IMMEDIATE(0, 6),
        ],
    )
    def test_uses_a_parameter_in_immediate_mode_as_the_value_itself(
        self, modes: int, first: int, second: int
    ) -> None:
        program = [modes + JZ, first, second, HALT, OUT, 11, OUT, 12, HALT, 6, 0, 20, 30]
        assert outputs_of(program) == [30]
