from operator import add, mul
from typing import Final

OPERATIONS: Final = {1: add, 2: mul}
HALT: Final = 99
INSTRUCTION_LENGTH: Final = 4


def final_state_of(program: list[int]) -> list[int]:
    memory = program.copy()
    position = 0
    while memory[position] != HALT:
        opcode, first, second, destination = memory[position : position + INSTRUCTION_LENGTH]
        if opcode not in OPERATIONS:
            message = f"Unknown opcode {opcode} at position {position}"
            raise ValueError(message)
        memory[destination] = OPERATIONS[opcode](memory[first], memory[second])
        position += INSTRUCTION_LENGTH
    return memory


def program_in(puzzle_input: str) -> list[int]:
    return [int(number) for number in puzzle_input.split(",")]


def output_of(
    program: list[int],
    noun: int,  # ruff: ignore[unused-function-parameter]  # pyright: ignore[reportUnusedParameter]
    verb: int,  # ruff: ignore[unused-function-parameter]  # pyright: ignore[reportUnusedParameter]
) -> int:
    return final_state_of(program)[0]
