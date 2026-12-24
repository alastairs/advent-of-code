from operator import add, eq, lt, mul
from typing import Final, NewType
lazy from collections.abc import Callable

type Program = list[int]
Memory = NewType("Memory", list[int])
Outputs = NewType("Outputs", list[int])

ADD: Final = 1
MULT: Final = 2
IN: Final = 3
OUT: Final = 4
LT: Final = 7
EQ: Final = 8
HALT: Final = 99
OPERATIONS: Final[dict[int, Callable[[int, int], int]]] = {ADD: add, MULT: mul}
COMPARISONS: Final[dict[int, Callable[[int, int], bool]]] = {LT: lt, EQ: eq}

IMMEDIATE: Final = 1


def program_in(puzzle_input: str) -> Program:
    return [int(number) for number in puzzle_input.split(",")]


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
            _, _, destination = parameters
            memory[destination] = _result_of(instruction, parameters, memory)
            program_counter += 4
        elif opcode in COMPARISONS:
            _, _, destination = parameters
            memory[destination] = _comparison_of(instruction, parameters, memory)
            program_counter += 4
        elif opcode == IN:
            memory[parameters[0]] = _required(program_input, program_counter)
            program_counter += 2
        elif opcode == OUT:
            outputs.append(_value_of(parameters[0], mode=instruction // 100, memory=memory))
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


def _comparison_of(instruction: int, parameters: list[int], memory: Memory) -> int:
    first, second, _ = parameters
    second_mode, first_mode = divmod(instruction // 100, 10)
    first_value = _value_of(first, first_mode, memory)
    second_value = _value_of(second, second_mode, memory)
    return 1 if COMPARISONS[instruction % 100](first_value, second_value) else 0


def _value_of(parameter: int, mode: int, memory: Memory) -> int:
    return parameter if mode == IMMEDIATE else memory[parameter]
