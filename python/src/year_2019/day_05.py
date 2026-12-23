def outputs_of(program: list[int]) -> list[int]:
    if program[0] == 99:  # ruff: ignore[magic-value-comparison]
        return []
    address = program[1]
    return [program[address]]
