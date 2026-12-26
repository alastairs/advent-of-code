import sys
from dataclasses import dataclass
from itertools import permutations
from typing import Final

from year_2019.intcode import outputs_of, program_in
lazy from year_2019.intcode import Program

PHASE_SETTINGS: Final = range(5)


@dataclass(frozen=True, slots=True)
class Amplifier:
    program: Program
    phase_setting: int

    def output_signal_for(self, input_signal: int) -> int:
        [output_signal] = outputs_of(self.program, [self.phase_setting, input_signal])
        return output_signal


def thruster_signal_from(amplifiers: list[Amplifier]) -> int:
    signal = 0
    for amplifier in amplifiers:
        signal = amplifier.output_signal_for(signal)
    return signal


def thruster_signal_from_feedback_loop(amplifiers: list[Amplifier]) -> int:
    signal = 0
    for amplifier in amplifiers:
        signal = amplifier.output_signal_for(signal)
    return signal


def highest_thruster_signal_from(program: Program) -> int:
    return max(
        thruster_signal_from([
            Amplifier(program, phase_setting) for phase_setting in phase_settings
        ])
        for phase_settings in permutations(PHASE_SETTINGS)
    )


if __name__ == "__main__":
    print(highest_thruster_signal_from(program_in(sys.stdin.read())))  # ruff: ignore[print]
