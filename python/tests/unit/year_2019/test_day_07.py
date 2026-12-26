from year_2019.day_07 import Amplifier, thruster_signal_from
from year_2019.intcode import HALT, IN, OUT


def test_an_amplifiers_program_is_given_its_phase_setting_first() -> None:
    amplifier = Amplifier([IN, 0, OUT, 0, HALT], phase_setting=2)
    assert amplifier.output_signal_for(input_signal=50) == 2


def test_an_amplifiers_program_is_given_its_input_signal_second() -> None:
    amplifier = Amplifier([IN, 0, IN, 1, OUT, 1, HALT], phase_setting=2)
    assert amplifier.output_signal_for(input_signal=50) == 50


def test_the_first_amplifiers_input_signal_is_0() -> None:
    amplifier = Amplifier([IN, 0, IN, 0, OUT, 0, HALT], phase_setting=2)
    assert thruster_signal_from([amplifier]) == 0
