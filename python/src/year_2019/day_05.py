from year_2019.intcode import outputs_of
lazy from year_2019.intcode import Program


def diagnostic_code_of(program: Program) -> int:
    return outputs_of(program)[-1]
