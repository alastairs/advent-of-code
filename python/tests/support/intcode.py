lazy from collections.abc import Sequence

from year_2019.intcode import start
lazy from year_2019.intcode import Program


def outputs_of(program: Program, inputs: Sequence[int] = ()) -> list[int]:
    computer = start(program)
    for program_input in inputs:
        computer.receive(program_input)
    return computer.outputs
