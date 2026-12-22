from year_2019.day_02 import final_state_of


def test_a_program_that_only_halts_is_left_unchanged() -> None:
    assert final_state_of([99]) == [99]


def test_opcode_1_adds_the_values_at_two_positions() -> None:
    assert final_state_of([1, 0, 0, 0, 99]) == [2, 0, 0, 0, 99]


def test_opcode_2_multiplies_the_values_at_two_positions() -> None:
    assert final_state_of([2, 3, 0, 3, 99]) == [2, 3, 0, 6, 99]
