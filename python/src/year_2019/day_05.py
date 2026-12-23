from year_2019.day_02 import HALT


def outputs_of(program: list[int]) -> list[int]:
    outputs: list[int] = []
    program_counter = 0
    while program[program_counter] != HALT:
        address = program[program_counter + 1]
        outputs.append(program[address])
        program_counter += 2
    return outputs
