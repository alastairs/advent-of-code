from year_2019.intcode import outputs_of
lazy from year_2019.intcode import Program


def diagnostic_code_of(program: Program) -> int:
    outputs = outputs_of(program, program_input=1)
    if not outputs:
        message = "No diagnostic code"
        raise ValueError(message)
    return outputs[-1]
