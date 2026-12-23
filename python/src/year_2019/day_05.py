from year_2019.day_02 import HALT


def outputs_of(program: list[int]) -> list[int]:
    outputs: list[int] = []
    position = 0
    while program[position] != HALT:
        address = program[position + 1]
        outputs.append(program[address])
        position += 2
    return outputs
