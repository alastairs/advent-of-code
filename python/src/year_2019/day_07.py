import sys
from dataclasses import dataclass, field
from itertools import permutations
from typing import Final

from year_2019.intcode import program_in, start
lazy from year_2019.intcode import Computer, Program

PHASE_SETTINGS: Final = range(5)


@dataclass(slots=True)
class Amplifier:
    program: Program
    phase_setting: int
    computer: Computer = field(init=False)

    def __post_init__(self) -> None:
        self.computer = start(self.program)
        self.computer.receive(self.phase_setting)

    def output_signal_for(self, input_signal: int) -> int:
        self.computer.receive(input_signal)
        return self.computer.outputs[-1]


def thruster_signal_from(amplifiers: list[Amplifier]) -> int:
    signal = 0
    for amplifier in amplifiers:
        signal = amplifier.output_signal_for(signal)
    return signal


def thruster_signal_from_feedback_loop(amplifiers: list[Amplifier]) -> int:
    return thruster_signal_from(amplifiers)


def highest_thruster_signal_from(program: Program) -> int:
    return max(
        thruster_signal_from([
            Amplifier(program, phase_setting) for phase_setting in phase_settings
        ])
        for phase_settings in permutations(PHASE_SETTINGS)
    )


if __name__ == "__main__":
    print(highest_thruster_signal_from(program_in(sys.stdin.read())))  # ruff: ignore[print]
