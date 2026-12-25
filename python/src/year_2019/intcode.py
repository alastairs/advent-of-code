from dataclasses import dataclass, field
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
JNZ: Final = 5  # Jump if not zero, which the puzzle calls jump-if-true.
LT: Final = 7
EQ: Final = 8
HALT: Final = 99
CALCULATIONS: Final[dict[int, Callable[[int, int], int]]] = {ADD: add, MULT: mul, LT: lt, EQ: eq}

IMMEDIATE: Final = 1


@dataclass(slots=True)
class Computer:
    memory: Memory
    program_input: int | None
    outputs: Outputs = field(default_factory=lambda: Outputs([]))
    program_counter: int = 0


@dataclass(frozen=True, slots=True)
class Operation:
    opcode: int
    size: int


def program_in(puzzle_input: str) -> Program:
    return [int(number) for number in puzzle_input.split(",")]


def outputs_of(program: Program, program_input: int | None = None) -> Outputs:
    return _run(program, program_input).outputs


def final_state_of(program: Program) -> Memory:
    return _run(program, program_input=None).memory


def _run(program: Program, program_input: int | None) -> Computer:
    computer = Computer(Memory(program.copy()), program_input)
    while computer.memory[computer.program_counter] != HALT:
        position = computer.program_counter
        instruction = computer.memory[position]
        opcode = instruction % 100
        if opcode not in OPERATIONS:
            message = f"Unknown opcode {opcode} at position {position}"
            raise ValueError(message)
        computer.program_counter += OPERATIONS[opcode].size
        parameters = computer.memory[position + 1 : computer.program_counter]
        if opcode in CALCULATIONS:
            _, _, destination = parameters
            computer.memory[destination] = _result_of(instruction, parameters, computer.memory)
        elif opcode == JNZ:
            _jump_if_not_zero(computer, parameters)
        elif opcode == IN:
            computer.memory[parameters[0]] = _required(computer.program_input, position)
        else:
            computer.outputs.append(
                _value_of(parameters[0], mode=instruction // 100, memory=computer.memory)
            )
    return computer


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
    return int(CALCULATIONS[instruction % 100](first_value, second_value))


def _jump_if_not_zero(computer: Computer, parameters: list[int]) -> None:
    condition, target = parameters
    if computer.memory[condition] != 0:
        computer.program_counter = computer.memory[target]


def _value_of(parameter: int, mode: int, memory: Memory) -> int:
    return parameter if mode == IMMEDIATE else memory[parameter]


OPERATIONS: Final = {
    operation.opcode: operation
    for operation in (
        Operation(ADD, size=4),
        Operation(MULT, size=4),
        Operation(IN, size=2),
        Operation(OUT, size=2),
        Operation(JNZ, size=3),
        Operation(LT, size=4),
        Operation(EQ, size=4),
    )
}
