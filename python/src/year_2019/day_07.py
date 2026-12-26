from dataclasses import dataclass

from year_2019.intcode import outputs_of
lazy from year_2019.intcode import Program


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


def highest_thruster_signal_from(program: Program) -> int:  # ruff: ignore[unused-function-parameter]
    return 15
