from collections import deque
from dataclasses import dataclass, field
from functools import partial
from operator import add, eq, lt, mul
from typing import Final, NewType
lazy from collections.abc import Callable, Mapping

type Program = list[int]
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
    _memory: Memory
    inputs: deque[int] = field(default_factory=deque)
    outputs: Outputs = field(default_factory=lambda: Outputs([]))
    program_counter: int = 0

    def run(self) -> None:
        while self._memory[self.program_counter] != HALT:
            position = self.program_counter
            modes, opcode = divmod(self._memory[position], 100)
            if opcode not in self.instruction_set:
                message = f"Unknown opcode {opcode} at position {position}"
                raise ValueError(message)
            is_waiting = opcode == IN and not self.inputs
            if is_waiting:
                return
            operation = self.instruction_set[opcode]
            self.program_counter += operation.size
            parameters = self._memory[position + 1 : self.program_counter]
            operation.run(self, Instruction(modes, parameters))

    def receive(self, program_input: int) -> None:
        self.inputs.append(program_input)
        self.run()

    def save_input(self, instruction: Instruction) -> None:
        [destination] = instruction.parameters
        self.save(self.inputs.popleft(), destination)

    def output(self, instruction: Instruction) -> None:
        [parameter] = instruction.parameters
        self.outputs.append(self.value_of(parameter, instruction.modes))

    def add(self, instruction: Instruction) -> None:
        self._calculate(add, instruction)

    def multiply(self, instruction: Instruction) -> None:
        self._calculate(mul, instruction)

    def less_than(self, instruction: Instruction) -> None:
        self._calculate(lt, instruction)

    def equals(self, instruction: Instruction) -> None:
        self._calculate(eq, instruction)

    def _calculate(self, calculation: Callable[[int, int], int], instruction: Instruction) -> None:
        *_, destination = instruction.parameters
        result = calculation(self.first_value(instruction), self.second_value(instruction))
        self.save(int(result), destination)

    def first_value(self, instruction: Instruction) -> int:
        return self.value_of(instruction.parameters[0], instruction.first_mode)

    def second_value(self, instruction: Instruction) -> int:
        return self.value_of(instruction.parameters[1], instruction.second_mode)

    def value_of(self, parameter: int, mode: int) -> int:
        return parameter if mode == IMMEDIATE else self.value_at(parameter)

    def value_at(self, position: int) -> int:
        return self._memory[position]

    def save(self, value: int, position: int) -> None:
        self._memory[position] = value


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


def read_program(puzzle_input: str) -> Program:
    return [int(number) for number in puzzle_input.split(",")]


def start(program: Program) -> Computer:
    computer = Computer(INSTRUCTION_SET, Memory(program.copy()))
    computer.run()
    return computer


def _jump_if(test: Callable[[int], bool], computer: Computer, instruction: Instruction) -> None:
    if test(computer.first_value(instruction)):
        computer.program_counter = computer.second_value(instruction)


def _is_not_zero(value: int) -> bool:
    return value != 0


def _is_zero(value: int) -> bool:
    return value == 0


INSTRUCTION_SET: Final = {
    ADD: Operation(size=4, run=Computer.add),
    MULT: Operation(size=4, run=Computer.multiply),
    IN: Operation(size=2, run=Computer.save_input),
    OUT: Operation(size=2, run=Computer.output),
    JNZ: Operation(size=3, run=partial(_jump_if, _is_not_zero)),
    JZ: Operation(size=3, run=partial(_jump_if, _is_zero)),
    LT: Operation(size=4, run=Computer.less_than),
    EQ: Operation(size=4, run=Computer.equals),
}
