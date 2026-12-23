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
        instruction = memory[program_counter]
        opcode = instruction % 100
        parameters = memory[program_counter + 1 : program_counter + 4]
        if opcode in OPERATIONS:
            result = _result_of(instruction, parameters, memory)
            destination = parameters[2]
            memory[destination] = result
            program_counter += 4
        elif opcode == IN:
            value = _required(program_input, program_counter)
            address = parameters[0]
            memory[address] = value
            program_counter += 2
        elif opcode == OUT:
            mode = instruction // 100
            outputs.append(_value_of(parameters[0], mode, memory))
            program_counter += 2
        else:
            message = f"Unknown opcode {opcode} at position {program_counter}"
            raise ValueError(message)
    return memory, outputs


def _required(program_input: int | None, position: int) -> int:
    if program_input is None:
        message = f"No input for opcode 3 at position {position}"
        raise ValueError(message)
    return program_input


def _result_of(instruction: int, parameters: list[int], memory: Memory) -> int:
    first, second, _ = parameters
    second_mode, first_mode = divmod(instruction // 100, 10)
    first_value = _value_of(first, first_mode, memory)
    second_value = _value_of(second, second_mode, memory)
    return OPERATIONS[instruction % 100](first_value, second_value)


def _value_of(parameter: int, mode: int, memory: Memory) -> int:
    return parameter if mode == IMMEDIATE else memory[parameter]
