from typing import Final

import pytest

from support.timing import SUPER_LINEAR_SLOWDOWN, slowdown_from_tenfold_input
from year_2019.day_07 import (
    Amplifier,
    highest_thruster_signal_from,
    highest_thruster_signal_from_feedback_loop,
    thruster_signal_from,
    thruster_signal_from_feedback_loop,
)
from year_2019.intcode import ADD, HALT, IN, OUT, read_program

ECHO_INPUT_SIGNAL: Final = [IN, 0, IN, 0, OUT, 0, HALT]
ADD_PHASE_SETTING_TO_INPUT_SIGNAL: Final = [IN, 0, IN, 1, ADD, 0, 1, 0, OUT, 0, HALT]


class TestAmplifier:
    def test_gives_its_program_the_phase_setting_first(self) -> None:
        phase_setting = 2
        amplifier = Amplifier([IN, 0, IN, 1, OUT, 0, HALT], phase_setting)
        assert amplifier.output_signal_for(input_signal=50) == phase_setting

    def test_gives_its_program_the_input_signal_second(self) -> None:
        input_signal = 50
        amplifier = Amplifier(ECHO_INPUT_SIGNAL, phase_setting=2)
        assert amplifier.output_signal_for(input_signal) == input_signal

    def test_carries_on_without_restarting_when_it_is_sent_another_signal(self) -> None:
        add_signals = [IN, 15, IN, 15, OUT, 15, IN, 16, ADD, 15, 16, 15, OUT, 15, HALT, 0, 0]
        amplifier = Amplifier(add_signals, phase_setting=5)
        _ = amplifier.output_signal_for(input_signal=50)
        assert amplifier.output_signal_for(input_signal=60) == 50 + 60

    def test_reports_a_program_that_gives_no_output_signal(self) -> None:
        amplifier = Amplifier([HALT], phase_setting=5)
        with pytest.raises(ValueError, match="No output signal"):
            _ = amplifier.output_signal_for(input_signal=50)

    def test_reports_a_later_input_signal_that_gets_no_output_signal(self) -> None:
        amplifier = Amplifier(ECHO_INPUT_SIGNAL, phase_setting=5)
        _ = amplifier.output_signal_for(input_signal=50)
        with pytest.raises(ValueError, match="No output signal"):
            _ = amplifier.output_signal_for(input_signal=60)

    def test_an_output_given_before_an_input_signal_arrives_is_not_an_answer_to_it(self) -> None:
        output_phase_setting_then_read_signal = [IN, 0, OUT, 0, IN, 0, HALT]
        amplifier = Amplifier(output_phase_setting_then_read_signal, phase_setting=5)
        with pytest.raises(ValueError, match="No output signal"):
            _ = amplifier.output_signal_for(input_signal=50)

    def test_the_last_of_many_outputs_for_an_input_signal_is_its_output_signal(self) -> None:
        last_output = 70
        output_three_times = [IN, 0, IN, 0, OUT, 11, OUT, 12, OUT, 13, HALT, 50, 60, last_output]
        amplifier = Amplifier(output_three_times, phase_setting=5)
        assert amplifier.output_signal_for(input_signal=40) == last_output


class TestAmplifiersInSeries:
    def test_no_amplifiers_send_a_signal_of_0_to_the_thrusters(self) -> None:
        assert thruster_signal_from([]) == 0

    def test_the_first_amplifiers_input_signal_is_0(self) -> None:
        amplifier = Amplifier(ECHO_INPUT_SIGNAL, phase_setting=2)
        assert thruster_signal_from([amplifier]) == 0

    def test_the_last_amplifiers_output_signal_is_sent_to_the_thrusters(self) -> None:
        last_output = 70
        amplifiers = [
            Amplifier([IN, 0, IN, 0, OUT, 7, HALT, 50], phase_setting=0),
            Amplifier([IN, 0, IN, 0, OUT, 7, HALT, 60], phase_setting=1),
            Amplifier([IN, 0, IN, 0, OUT, 7, HALT, last_output], phase_setting=2),
        ]
        assert thruster_signal_from(amplifiers) == last_output

    def test_each_later_amplifiers_input_signal_is_the_output_signal_of_the_one_before(
        self,
    ) -> None:
        amplifiers = [
            Amplifier(ADD_PHASE_SETTING_TO_INPUT_SIGNAL, phase_setting=1),
            Amplifier(ADD_PHASE_SETTING_TO_INPUT_SIGNAL, phase_setting=2),
            Amplifier(ADD_PHASE_SETTING_TO_INPUT_SIGNAL, phase_setting=4),
        ]
        assert thruster_signal_from(amplifiers) == 1 + 2 + 4

    def test_time_to_send_a_signal_through_lots_of_amplifiers_grows_in_step_with_their_number(
        self,
    ) -> None:
        echo_every_signal = [IN, 0, IN, 0, OUT, 0, 1106, 0, 2]
        amplifier = Amplifier(echo_every_signal, phase_setting=2)
        assert (
            slowdown_from_tenfold_input(thruster_signal_from, [amplifier]) < SUPER_LINEAR_SLOWDOWN
        )

    def test_each_phase_setting_from_0_to_4_is_used_exactly_once(self) -> None:
        add_phase_setting_plus_1 = [IN, 0, IN, 1, ADD, 0, 1, 0, 101, 1, 0, 0, OUT, 0, HALT]
        assert highest_thruster_signal_from(add_phase_setting_plus_1) == 1 + 2 + 3 + 4 + 5

    def test_the_highest_signal_is_the_largest_from_any_order_of_the_phase_settings(self) -> None:
        program = read_program("""
            3,31,3,32,1002,32,10,32,1001,31,-2,31,1007,31,0,33,
            1002,33,7,33,1,33,31,31,1,32,31,31,4,31,99,0,0,0
        """)
        assert highest_thruster_signal_from(program) == 65210


class TestFeedbackLoop:
    def test_no_amplifiers_send_a_signal_of_0_to_the_thrusters(self) -> None:
        assert thruster_signal_from_feedback_loop([]) == 0

    def test_the_first_amplifier_is_sent_a_signal_of_0_to_start_the_process(self) -> None:
        input_signal = 0
        phase_setting = 5
        amplifier = Amplifier(ADD_PHASE_SETTING_TO_INPUT_SIGNAL, phase_setting)
        assert thruster_signal_from_feedback_loop([amplifier]) == input_signal + phase_setting

    def test_each_later_amplifier_is_sent_the_output_signal_of_the_one_before(self) -> None:
        append_phase_setting = [IN, 0, IN, 1, 1002, 1, 10, 1, ADD, 0, 1, 0, OUT, 0, HALT]
        amplifiers = [
            Amplifier(append_phase_setting, phase_setting=5),
            Amplifier(append_phase_setting, phase_setting=6),
            Amplifier(append_phase_setting, phase_setting=7),
        ]
        assert thruster_signal_from_feedback_loop(amplifiers) == 567

    def test_the_last_amplifiers_output_signal_is_sent_back_to_the_first(self) -> None:
        append_phase_setting = [IN, 28, 1002, 28, 10, 28, ADD, 27, 28, 28, OUT, 28]
        append_twice = [IN, 27, *append_phase_setting, *append_phase_setting, HALT, 0, 0]
        amplifiers = [
            Amplifier(append_twice, phase_setting=5),
            Amplifier(append_twice, phase_setting=6),
            Amplifier(append_twice, phase_setting=7),
        ]
        assert thruster_signal_from_feedback_loop(amplifiers) == 567567

    def test_reports_an_amplifier_that_halts_before_a_signal_arrives(self) -> None:
        amplifier = Amplifier([IN, 0, HALT], phase_setting=5)
        with pytest.raises(ValueError, match="No output signal"):
            _ = thruster_signal_from_feedback_loop([amplifier])

    def test_time_to_send_a_signal_round_lots_of_times_grows_in_step_with_their_number(
        self,
    ) -> None:
        def send_round(trips: list[int]) -> int:
            amplifier = Amplifier([IN, 0, *trips, HALT], phase_setting=5)
            return thruster_signal_from_feedback_loop([amplifier])

        assert slowdown_from_tenfold_input(send_round, [IN, 1, OUT, 1]) < SUPER_LINEAR_SLOWDOWN

    def test_each_phase_setting_from_5_to_9_is_used_exactly_once(self) -> None:
        highest_signal = highest_thruster_signal_from_feedback_loop(
            ADD_PHASE_SETTING_TO_INPUT_SIGNAL
        )
        assert highest_signal == 5 + 6 + 7 + 8 + 9

    def test_the_highest_signal_is_the_largest_from_any_order_of_the_phase_settings(self) -> None:
        program = read_program("""
            3,52,1001,52,-5,52,3,53,1,52,56,54,1007,54,5,55,1005,55,26,1001,54,
            -5,54,1105,1,12,1,53,54,53,1008,54,0,55,1001,55,1,55,2,53,55,53,4,
            53,1001,56,-1,56,1005,56,6,99,0,0,0,0,10
        """)
        assert highest_thruster_signal_from_feedback_loop(program) == 18216
