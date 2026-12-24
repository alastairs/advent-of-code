import sys
from typing import Final

from year_2019.intcode import outputs_of, program_in
lazy from year_2019.intcode import Program

AIR_CONDITIONER: Final = 1


def diagnostic_code_of(program: Program) -> int:
    outputs = outputs_of(program, program_input=AIR_CONDITIONER)
    if not outputs:
        message = "No diagnostic code"
        raise ValueError(message)
    *test_results, diagnostic_code = outputs
    if any(test_results):
        message = "Diagnostic test failed"
        raise ValueError(message)
    return diagnostic_code


if __name__ == "__main__":
    print(diagnostic_code_of(program_in(sys.stdin.read())))  # ruff: ignore[print]
