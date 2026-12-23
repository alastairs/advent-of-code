from typing import Final

from year_2019.day_02 import HALT, OPERATIONS

IN: Final = 3
OUT: Final = 4


def outputs_of(program: list[int], program_input: int) -> list[int]:
    memory = program.copy()
    outputs: list[int] = []
    program_counter = 0
    while memory[program_counter] != HALT:
        opcode = memory[program_counter]
        if opcode in OPERATIONS:
            first, second, destination = memory[program_counter + 1 : program_counter + 4]
            memory[destination] = OPERATIONS[opcode](memory[first], memory[second])
            program_counter += 4
        elif opcode == IN:
            address = memory[program_counter + 1]
            memory[address] = program_input
            program_counter += 2
        elif opcode == OUT:
            address = memory[program_counter + 1]
            outputs.append(memory[address])
            program_counter += 2
        else:
            message = f"Unknown opcode {opcode} at position {program_counter}"
            raise ValueError(message)
    return outputs
