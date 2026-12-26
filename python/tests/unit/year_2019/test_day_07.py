from typing import Final

from year_2019.day_07 import Amplifier, thruster_signal_from
from year_2019.intcode import HALT, IN, OUT

ECHO_INPUT_SIGNAL: Final = [IN, 0, IN, 0, OUT, 0, HALT]


def test_an_amplifiers_program_is_given_its_phase_setting_first() -> None:
    phase_setting = 2
    amplifier = Amplifier([IN, 0, OUT, 0, HALT], phase_setting)
    assert amplifier.output_signal_for(input_signal=50) == phase_setting


def test_an_amplifiers_program_is_given_its_input_signal_second() -> None:
    input_signal = 50
    amplifier = Amplifier(ECHO_INPUT_SIGNAL, phase_setting=2)
    assert amplifier.output_signal_for(input_signal) == input_signal


def test_the_first_amplifiers_input_signal_is_0() -> None:
    amplifier = Amplifier(ECHO_INPUT_SIGNAL, phase_setting=2)
    assert thruster_signal_from([amplifier]) == 0


def test_the_last_amplifiers_output_signal_is_sent_to_the_thrusters() -> None:
    last_output = 70
    amplifiers = [
        Amplifier([OUT, 3, HALT, 50], phase_setting=0),
        Amplifier([OUT, 3, HALT, 60], phase_setting=1),
        Amplifier([OUT, 3, HALT, last_output], phase_setting=2),
    ]
    assert thruster_signal_from(amplifiers) == last_output
