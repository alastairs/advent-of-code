from typing import Final

from year_2019.day_02 import ADD, HALT, MULT

IN: Final = 3


def outputs_of(program: list[int], program_input: int) -> list[int]:
    memory = program.copy()
    outputs: list[int] = []
    program_counter = 0
    while memory[program_counter] != HALT:
        opcode = memory[program_counter]
        address = memory[program_counter + 1]
        if opcode == ADD:
            first, second, destination = memory[program_counter + 1 : program_counter + 4]
            memory[destination] = memory[first] + memory[second]
            program_counter += 4
        elif opcode == MULT:
            first, second, destination = memory[program_counter + 1 : program_counter + 4]
            memory[destination] = memory[first] * memory[second]
            program_counter += 4
        elif opcode == IN:
            memory[address] = program_input
            program_counter += 2
        else:
            outputs.append(memory[address])
            program_counter += 2
    return outputs
