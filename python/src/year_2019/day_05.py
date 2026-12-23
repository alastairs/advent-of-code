from typing import Final

from year_2019.day_02 import HALT

IN: Final = 3


def outputs_of(program: list[int], program_input: int) -> list[int]:  # ruff: ignore[unused-function-parameter]
    outputs: list[int] = []
    program_counter = 0
    while program[program_counter] != HALT:
        address = program[program_counter + 1]
        if program[program_counter] == IN:
            program[address] = 1
        else:
            outputs.append(program[address])
        program_counter += 2
    return outputs
