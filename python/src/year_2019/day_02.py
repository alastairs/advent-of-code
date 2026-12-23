import sys
from itertools import product
from operator import add, mul
from typing import Final

ADD: Final = 1
MULT: Final = 2
HALT: Final = 99
OPERATIONS: Final = {ADD: add, MULT: mul}
INSTRUCTION_SIZE: Final = 4
POSSIBLE_INPUTS: Final = range(100)


def program_in(puzzle_input: str) -> list[int]:
    return [int(number) for number in puzzle_input.split(",")]


def final_state_of(program: list[int]) -> list[int]:
    memory = program.copy()
    position = 0
    while memory[position] != HALT:
        opcode, first, second, destination = memory[position : position + INSTRUCTION_SIZE]
        if opcode not in OPERATIONS:
            message = f"Unknown opcode {opcode} at position {position}"
            raise ValueError(message)
        memory[destination] = OPERATIONS[opcode](memory[first], memory[second])
        position += INSTRUCTION_SIZE
    return memory


def output_of(program: list[int], noun: int, verb: int) -> int:
    opcode, _, _, *rest = program
    return final_state_of([opcode, noun, verb, *rest])[0]


def noun_and_verb_for(program: list[int], output: int) -> tuple[int, int]:
    for noun, verb in product(POSSIBLE_INPUTS, POSSIBLE_INPUTS):
        if output_of(program, noun, verb) == output:
            return noun, verb
    message = f"No noun and verb output {output}"
    raise ValueError(message)


if __name__ == "__main__":
    gravity_program = program_in(sys.stdin.read())
    print(output_of(gravity_program, noun=12, verb=2))  # ruff: ignore[print]
    found_noun, found_verb = noun_and_verb_for(gravity_program, output=19690720)
    print(100 * found_noun + found_verb)  # ruff: ignore[print]
