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


def program_in(puzzle_input: str) -> Program:
    return [int(number) for number in puzzle_input.split(",")]


def outputs_of(program: Program, program_input: int | None = None) -> Outputs:
    return _run(program, program_input).outputs


def final_state_of(program: Program) -> Memory:
    return _run(program, program_input=None).memory


def _run(program: Program, program_input: int | None) -> Computer:
    computer = Computer(Memory(program.copy()), program_input)
    while computer.memory[computer.program_counter] != HALT:
        instruction = computer.memory[computer.program_counter]
        opcode = instruction % 100
        parameters = computer.memory[computer.program_counter + 1 : computer.program_counter + 4]
        if opcode in CALCULATIONS:
            _, _, destination = parameters
            computer.memory[destination] = _result_of(instruction, parameters, computer.memory)
            computer.program_counter += 4
        elif opcode == JNZ:
            computer.program_counter = _position_after_jump(
                parameters, computer.memory, computer.program_counter
            )
        elif opcode == IN:
            computer.memory[parameters[0]] = _required(
                computer.program_input, computer.program_counter
            )
            computer.program_counter += 2
        elif opcode == OUT:
            computer.outputs.append(
                _value_of(parameters[0], mode=instruction // 100, memory=computer.memory)
            )
            computer.program_counter += 2
        else:
            message = f"Unknown opcode {opcode} at position {computer.program_counter}"
            raise ValueError(message)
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


def _position_after_jump(parameters: list[int], memory: Memory, program_counter: int) -> int:
    condition, target = parameters[:2]
    return memory[target] if memory[condition] != 0 else program_counter + 3


def _value_of(parameter: int, mode: int, memory: Memory) -> int:
    return parameter if mode == IMMEDIATE else memory[parameter]
