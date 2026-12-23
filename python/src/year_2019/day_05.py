from typing import Final

from year_2019.intcode import outputs_of
lazy from year_2019.intcode import Program

AIR_CONDITIONER: Final = 1


def diagnostic_code_of(program: Program) -> int:
    outputs = outputs_of(program, program_input=AIR_CONDITIONER)
    if not outputs:
        message = "No diagnostic code"
        raise ValueError(message)
    if len(outputs) > 1 and outputs[0] > 0:
        message = "Diagnostic test failed"
        raise ValueError(message)
    return outputs[-1]
