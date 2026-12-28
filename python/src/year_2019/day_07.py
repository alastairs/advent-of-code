import sys
from itertools import permutations
from typing import Final
lazy from collections.abc import Iterable, Iterator

from year_2019.intcode import Computer, read_program
lazy from year_2019.intcode import Program

SERIES_PHASE_SETTINGS: Final = range(5)
FEEDBACK_LOOP_PHASE_SETTINGS: Final = range(5, 10)


class Amplifier:
    def __init__(self, program: Program, phase_setting: int) -> None:
        self._computer: Final = Computer.start(program)
        self._computer.receive(phase_setting)

    @property
    def has_halted(self) -> bool:
        return self._computer.has_halted

    def output_signal_for(self, input_signal: int) -> int:
        self._computer.receive(input_signal)
        output_signals = self._computer.outputs_since_last_input
        if not output_signals:
            message = "No output signal"
            raise ValueError(message)
        return output_signals[-1]


def thruster_signal_from(amplifiers: list[Amplifier]) -> int:
    return send_through(amplifiers, signal=0)


def send_through(amplifiers: list[Amplifier], signal: int) -> int:
    for amplifier in amplifiers:
        signal = amplifier.output_signal_for(signal)
    return signal


def thruster_signal_from_feedback_loop(amplifiers: list[Amplifier]) -> int:
    signal = thruster_signal_from(amplifiers)
    while not all(amplifier.has_halted for amplifier in amplifiers):
        signal = send_through(amplifiers, signal)
    return signal


def highest_thruster_signal_from(program: Program) -> int:
    return max(
        thruster_signal_from(amplifiers)
        for amplifiers in amplifiers_in_every_order(program, SERIES_PHASE_SETTINGS)
    )


def highest_thruster_signal_from_feedback_loop(program: Program) -> int:
    return max(
        thruster_signal_from_feedback_loop(amplifiers)
        for amplifiers in amplifiers_in_every_order(program, FEEDBACK_LOOP_PHASE_SETTINGS)
    )


def amplifiers_in_every_order(
    program: Program, phase_settings: Iterable[int]
) -> Iterator[list[Amplifier]]:
    for order in permutations(phase_settings):
        yield [Amplifier(program, phase_setting) for phase_setting in order]


if __name__ == "__main__":
    program = read_program(sys.stdin.read())
    print(highest_thruster_signal_from(program))  # ruff: ignore[print]
    print(highest_thruster_signal_from_feedback_loop(program))  # ruff: ignore[print]
