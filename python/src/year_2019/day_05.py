from typing import Final

from year_2019.day_02 import HALT

IN: Final = 3


def outputs_of(program: list[int], program_input: int) -> list[int]:
    program = program.copy()
    outputs: list[int] = []
    program_counter = 0
    while program[program_counter] != HALT:
        opcode = program[program_counter]
        address = program[program_counter + 1]
        if opcode == IN:
            program[address] = program_input
        else:
            outputs.append(program[address])
        program_counter += 2
    return outputs
