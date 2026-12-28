import sys
from typing import Final

from year_2019.intcode import Computer, read_program
lazy from year_2019.intcode import Program

AIR_CONDITIONER: Final = 1
THERMAL_RADIATOR_CONTROLLER: Final = 5


def diagnostic_code_of(program: Program, program_input: int) -> int:
    computer = Computer.start(program)
    computer.receive(program_input)
    if not computer.outputs:
        message = "No diagnostic code"
        raise ValueError(message)
    *test_results, diagnostic_code = computer.outputs
    if any(test_results):
        message = "Diagnostic test failed"
        raise ValueError(message)
    return diagnostic_code


if __name__ == "__main__":
    program = read_program(sys.stdin.read())
    print(diagnostic_code_of(program, program_input=AIR_CONDITIONER))  # ruff: ignore[print]
    print(diagnostic_code_of(program, program_input=THERMAL_RADIATOR_CONTROLLER))  # ruff: ignore[print]
