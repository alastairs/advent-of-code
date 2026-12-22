from typing import Final

HALT: Final = 99


def final_state_of(program: list[int]) -> list[int]:
    if program[0] != HALT:
        _, first, second, destination = program[:4]
        program[destination] = program[first] + program[second]
    return program
