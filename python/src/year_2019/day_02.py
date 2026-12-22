from operator import add, mul
from typing import Final

OPERATIONS: Final = {1: add, 2: mul}
HALT: Final = 99
INSTRUCTION_LENGTH: Final = 4


def final_state_of(program: list[int]) -> list[int]:
    position = 0
    while program[position] != HALT:
        opcode, first, second, destination = program[position : position + INSTRUCTION_LENGTH]
        if opcode not in OPERATIONS:
            message = f"Unknown opcode {opcode} at position {position}"
            raise ValueError(message)
        program[destination] = OPERATIONS[opcode](program[first], program[second])
        position += INSTRUCTION_LENGTH
    return program
