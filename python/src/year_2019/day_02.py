import sys
from itertools import product
from typing import Final

from year_2019.intcode import final_state_of

POSSIBLE_INPUTS: Final = range(100)


def program_in(puzzle_input: str) -> list[int]:
    return [int(number) for number in puzzle_input.split(",")]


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
