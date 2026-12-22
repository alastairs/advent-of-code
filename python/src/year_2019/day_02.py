from operator import add, mul
from typing import Final

ADD: Final = 1
HALT: Final = 99


def final_state_of(program: list[int]) -> list[int]:
    if program[0] != HALT:
        opcode, first, second, destination = program[:4]
        operation = add if opcode == ADD else mul
        program[destination] = operation(program[first], program[second])
    return program
