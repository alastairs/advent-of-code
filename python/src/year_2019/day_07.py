from year_2019.intcode import outputs_of
lazy from year_2019.intcode import Program


def output_signal_of(program: Program, phase_setting: int, input_signal: int) -> int:
    [output_signal] = outputs_of(program, [phase_setting, input_signal])
    return output_signal
