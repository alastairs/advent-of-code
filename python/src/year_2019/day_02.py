from operator import add, mul
from typing import Final

ADD: Final = 1
HALT: Final = 99
INSTRUCTION_LENGTH: Final = 4


def final_state_of(program: list[int]) -> list[int]:
    position = 0
    while program[position] != HALT:
        opcode, first, second, destination = program[position : position + INSTRUCTION_LENGTH]
        operation = add if opcode == ADD else mul
        program[destination] = operation(program[first], program[second])
        position += INSTRUCTION_LENGTH
    return program
