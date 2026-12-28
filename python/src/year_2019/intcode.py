from collections import deque
from dataclasses import dataclass, field
from functools import partial
from operator import add, eq, lt, mul
from typing import Final, NewType
lazy from collections.abc import Callable, Mapping, Sequence

type Program = list[int]
type Inputs = Sequence[int]
Memory = NewType("Memory", list[int])
Outputs = NewType("Outputs", list[int])

ADD: Final = 1
MULT: Final = 2
IN: Final = 3
OUT: Final = 4
JNZ: Final = 5  # Jump if not zero, which the puzzle calls jump-if-true.
JZ: Final = 6  # Jump if zero, which the puzzle calls jump-if-false.
LT: Final = 7
EQ: Final = 8
HALT: Final = 99

IMMEDIATE: Final = 1


@dataclass(slots=True)
class Computer:
    instruction_set: Mapping[int, Operation]
    memory: Memory
    inputs: deque[int]
    outputs: Outputs = field(default_factory=lambda: Outputs([]))
    program_counter: int = 0

    def run(self) -> None:
        while self.memory[self.program_counter] != HALT:
            position = self.program_counter
            modes, opcode = divmod(self.memory[position], 100)
            if opcode not in self.instruction_set:
                message = f"Unknown opcode {opcode} at position {position}"
                raise ValueError(message)
            is_waiting = opcode == IN and not self.inputs
            if is_waiting:
                return
            operation = self.instruction_set[opcode]
            self.program_counter += operation.size
            parameters = self.memory[position + 1 : self.program_counter]
            operation.run(self, Instruction(modes, parameters))

    def receive(self, program_input: int) -> None:
        self.inputs.append(program_input)
        self.run()

    def first_value(self, instruction: Instruction) -> int:
        return self.value_of(instruction.parameters[0], instruction.first_mode)

    def second_value(self, instruction: Instruction) -> int:
        return self.value_of(instruction.parameters[1], instruction.second_mode)

    def value_of(self, parameter: int, mode: int) -> int:
        return parameter if mode == IMMEDIATE else self.memory[parameter]


@dataclass(frozen=True, slots=True)
class Instruction:
    modes: int
    parameters: list[int]

    @property
    def first_mode(self) -> int:
        return self.modes % 10

    @property
    def second_mode(self) -> int:
        return self.modes // 10


@dataclass(frozen=True, slots=True)
class Operation:
    size: int
    run: Callable[[Computer, Instruction], None]


def program_in(puzzle_input: str) -> Program:
    return [int(number) for number in puzzle_input.split(",")]


def outputs_of(program: Program, inputs: Inputs = ()) -> Outputs:
    computer = start(program)
    for program_input in inputs:
        computer.receive(program_input)
    return computer.outputs


def final_state_of(program: Program) -> Memory:
    return start(program).memory


def start(program: Program) -> Computer:
    return _run(program, inputs=())


def _run(program: Program, inputs: Inputs) -> Computer:
    computer = Computer(INSTRUCTION_SET, Memory(program.copy()), deque(inputs))
    computer.run()
    return computer


def _save_input(computer: Computer, instruction: Instruction) -> None:
    [destination] = instruction.parameters
    computer.memory[destination] = computer.inputs.popleft()


def _output(computer: Computer, instruction: Instruction) -> None:
    [parameter] = instruction.parameters
    computer.outputs.append(computer.value_of(parameter, instruction.modes))


def _calculate(
    calculation: Callable[[int, int], int], computer: Computer, instruction: Instruction
) -> None:
    *_, destination = instruction.parameters
    result = calculation(computer.first_value(instruction), computer.second_value(instruction))
    computer.memory[destination] = int(result)


def _jump_if(test: Callable[[int], bool], computer: Computer, instruction: Instruction) -> None:
    if test(computer.first_value(instruction)):
        computer.program_counter = computer.second_value(instruction)


def _is_not_zero(value: int) -> bool:
    return value != 0


def _is_zero(value: int) -> bool:
    return value == 0


INSTRUCTION_SET: Final = {
    ADD: Operation(size=4, run=partial(_calculate, add)),
    MULT: Operation(size=4, run=partial(_calculate, mul)),
    IN: Operation(size=2, run=_save_input),
    OUT: Operation(size=2, run=_output),
    JNZ: Operation(size=3, run=partial(_jump_if, _is_not_zero)),
    JZ: Operation(size=3, run=partial(_jump_if, _is_zero)),
    LT: Operation(size=4, run=partial(_calculate, lt)),
    EQ: Operation(size=4, run=partial(_calculate, eq)),
}
