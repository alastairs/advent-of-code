from year_2019.day_07 import output_signal_of
from year_2019.intcode import HALT, IN, OUT


def test_an_amplifiers_program_is_given_its_phase_setting_first() -> None:
    assert output_signal_of([IN, 0, OUT, 0, HALT], phase_setting=2, input_signal=50) == 2


def test_an_amplifiers_program_is_given_its_input_signal_second() -> None:
    program = [IN, 0, IN, 1, OUT, 1, HALT]
    assert output_signal_of(program, phase_setting=2, input_signal=50) == 50
