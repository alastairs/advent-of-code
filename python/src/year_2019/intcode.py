from dataclasses import dataclass, field
from functools import partial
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

IMMEDIATE: Final = 1


@dataclass(slots=True)
class Computer:
    memory: Memory
    program_input: int | None
    outputs: Outputs = field(default_factory=lambda: Outputs([]))
    program_counter: int = 0

    def run(self) -> None:
        while self.memory[self.program_counter] != HALT:
            position = self.program_counter
            modes, opcode = divmod(self.memory[position], 100)
            if opcode not in OPERATIONS:
                message = f"Unknown opcode {opcode} at position {position}"
                raise ValueError(message)
            operation = OPERATIONS[opcode]
            self.program_counter += operation.size
            parameters = self.memory[position + 1 : self.program_counter]
            operation.run(self, Instruction(position, modes, parameters))


@dataclass(frozen=True, slots=True)
class Instruction:
    position: int
    modes: int
    parameters: list[int]


@dataclass(frozen=True, slots=True)
class Operation:
    opcode: int
    size: int
    run: Callable[[Computer, Instruction], None]


def program_in(puzzle_input: str) -> Program:
    return [int(number) for number in puzzle_input.split(",")]


def outputs_of(program: Program, program_input: int | None = None) -> Outputs:
    return _run(program, program_input).outputs


def final_state_of(program: Program) -> Memory:
    return _run(program, program_input=None).memory


def _run(program: Program, program_input: int | None) -> Computer:
    computer = Computer(Memory(program.copy()), program_input)
    computer.run()
    return computer


def _save_input(computer: Computer, instruction: Instruction) -> None:
    if computer.program_input is None:
        message = f"No input for opcode 3 at position {instruction.position}"
        raise ValueError(message)
    [destination] = instruction.parameters
    computer.memory[destination] = computer.program_input


def _output(computer: Computer, instruction: Instruction) -> None:
    [parameter] = instruction.parameters
    computer.outputs.append(_value_of(parameter, instruction.modes, computer.memory))


def _calculate(
    calculation: Callable[[int, int], int], computer: Computer, instruction: Instruction
) -> None:
    first, second, destination = instruction.parameters
    second_mode, first_mode = divmod(instruction.modes, 10)
    first_value = _value_of(first, first_mode, computer.memory)
    second_value = _value_of(second, second_mode, computer.memory)
    computer.memory[destination] = int(calculation(first_value, second_value))


def _jump_if_not_zero(computer: Computer, instruction: Instruction) -> None:
    condition, target = instruction.parameters
    if computer.memory[condition] != 0:
        computer.program_counter = computer.memory[target]


def _value_of(parameter: int, mode: int, memory: Memory) -> int:
    return parameter if mode == IMMEDIATE else memory[parameter]


OPERATIONS: Final = {
    operation.opcode: operation
    for operation in (
        Operation(ADD, size=4, run=partial(_calculate, add)),
        Operation(MULT, size=4, run=partial(_calculate, mul)),
        Operation(IN, size=2, run=_save_input),
        Operation(OUT, size=2, run=_output),
        Operation(JNZ, size=3, run=_jump_if_not_zero),
        Operation(LT, size=4, run=partial(_calculate, lt)),
        Operation(EQ, size=4, run=partial(_calculate, eq)),
    )
}
