from year_2019.day_02 import final_state_of


def test_a_program_that_only_halts_is_left_unchanged() -> None:
    assert final_state_of([99]) == [99]
