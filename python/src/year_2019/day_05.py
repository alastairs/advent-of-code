from typing import Final

from year_2019.day_02 import HALT

IN: Final = 3


def outputs_of(program: list[int], program_input: int) -> list[int]:
    memory = program.copy()
    outputs: list[int] = []
    program_counter = 0
    while memory[program_counter] != HALT:
        opcode = memory[program_counter]
        address = memory[program_counter + 1]
        if opcode == IN:
            memory[address] = program_input
        else:
            outputs.append(memory[address])
        program_counter += 2
    return outputs
