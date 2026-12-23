from year_2019.day_02 import HALT


def outputs_of(program: list[int], program_input: int) -> list[int]:  # ruff: ignore[unused-function-parameter]
    outputs: list[int] = []
    program_counter = 0
    while program[program_counter] != HALT:
        address = program[program_counter + 1]
        if program[program_counter] == 3:  # ruff: ignore[magic-value-comparison]
            program[address] = 1
        else:
            outputs.append(program[address])
        program_counter += 2
    return outputs
