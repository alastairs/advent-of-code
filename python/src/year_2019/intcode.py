from operator import add, mul
from typing import Final, NewType
lazy from collections.abc import Callable

type Program = list[int]
Memory = NewType("Memory", list[int])
Outputs = NewType("Outputs", list[int])

ADD: Final = 1
MULT: Final = 2
IN: Final = 3
OUT: Final = 4
HALT: Final = 99
OPERATIONS: Final[dict[int, Callable[[int, int], int]]] = {ADD: add, MULT: mul}

IMMEDIATE: Final = 1


def outputs_of(program: Program, program_input: int | None = None) -> Outputs:
    _, outputs = _run(program, program_input)
    return outputs


def final_state_of(program: Program) -> Memory:
    memory, _ = _run(program, program_input=None)
    return memory


def _run(program: Program, program_input: int | None) -> tuple[Memory, Outputs]:
    memory = Memory(program.copy())
    outputs = Outputs([])
    program_counter = 0
    while memory[program_counter] != HALT:
        opcode = memory[program_counter] % 100
        parameters = memory[program_counter + 1 : program_counter + 4]
        if opcode in OPERATIONS:
            first, second, destination = parameters
            second_mode, first_mode = divmod(memory[program_counter] // 100, 10)
            first_value = _value_of(first, first_mode, memory)
            second_value = _value_of(second, second_mode, memory)
            memory[destination] = OPERATIONS[opcode](first_value, second_value)
            program_counter += 4
        elif opcode == IN:
            if program_input is None:
                message = f"No input for opcode 3 at position {program_counter}"
                raise ValueError(message)
            address = parameters[0]
            memory[address] = program_input
            program_counter += 2
        elif opcode == OUT:
            mode = memory[program_counter] // 100
            outputs.append(_value_of(parameters[0], mode, memory))
            program_counter += 2
        else:
            message = f"Unknown opcode {opcode} at position {program_counter}"
            raise ValueError(message)
    return memory, outputs


def _value_of(parameter: int, mode: int, memory: Memory) -> int:
    return parameter if mode == IMMEDIATE else memory[parameter]
