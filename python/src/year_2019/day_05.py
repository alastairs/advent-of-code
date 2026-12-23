from year_2019.day_02 import HALT


def outputs_of(program: list[int]) -> list[int]:
    if program[0] == HALT:
        return []
    address = program[1]
    return [program[address]]
