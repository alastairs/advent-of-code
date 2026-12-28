from collections import deque
from dataclasses import dataclass, field
from operator import add, eq, lt, mul
from typing import Final, Self
lazy from collections.abc import Callable

type Program = list[int]
type Outputs = list[int]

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


class Memory:
    def __init__(self, program: Program) -> None:
        self._values: Final = program.copy()

    def value_at(self, position: int) -> int:
        return self._values[position]

    def values_between(self, start: int, end: int) -> list[int]:
        return self._values[start:end]

    def save(self, value: int, position: int) -> None:
        self._values[position] = value


@dataclass(slots=True)
class Computer:
    _memory: Memory
    _inputs: deque[int] = field(default_factory=deque)
    outputs: Outputs = field(default_factory=list)
    _program_counter: int = 0
    _outputs_before_last_input: int = 0

    @classmethod
    def start(cls, program: Program) -> Self:
        computer = cls(Memory(program))
        computer._run()
        return computer

    @property
    def has_halted(self) -> bool:
        return self._memory.value_at(self._program_counter) == HALT

    @property
    def _is_waiting(self) -> bool:
        opcode = self._memory.value_at(self._program_counter) % 100
        return opcode == IN and not self._inputs

    def _run(self) -> None:
        while not (self.has_halted or self._is_waiting):
            self._run_next_instruction()

    def _run_next_instruction(self) -> None:
        instruction = self._decode_instruction()
        operation = INSTRUCTION_SET[instruction.opcode]
        self._program_counter += operation.size
        operation.run(self, instruction)

    def _decode_instruction(self) -> Instruction:
        position = self._program_counter
        modes, opcode = divmod(self._memory.value_at(position), 100)
        if opcode not in INSTRUCTION_SET:
            message = f"Unknown opcode {opcode} at position {position}"
            raise ValueError(message)
        end = position + INSTRUCTION_SET[opcode].size
        parameters = self._memory.values_between(position + 1, end)
        return Instruction(self._memory, opcode, modes, parameters)

    def receive(self, program_input: int) -> None:
        self._outputs_before_last_input = len(self.outputs)
        self._inputs.append(program_input)
        self._run()

    @property
    def outputs_since_last_input(self) -> Outputs:
        return self.outputs[self._outputs_before_last_input :]

    def save_input(self, instruction: Instruction) -> None:
        self._memory.save(self._inputs.popleft(), instruction.destination)

    def output(self, instruction: Instruction) -> None:
        self.outputs.append(instruction.first_value)

    def calculate(self, instruction: Instruction) -> None:
        calculation = ARITHMETIC_LOGIC_UNIT[instruction.opcode]
        result = calculation(instruction.first_value, instruction.second_value)
        self._memory.save(int(result), instruction.destination)

    def jump_if_not_zero(self, instruction: Instruction) -> None:
        if instruction.first_value != 0:
            self._program_counter = instruction.second_value

    def jump_if_zero(self, instruction: Instruction) -> None:
        if instruction.first_value == 0:
            self._program_counter = instruction.second_value

    def value_at(self, position: int) -> int:
        return self._memory.value_at(position)


@dataclass(frozen=True, slots=True)
class Instruction:
    memory: Memory
    opcode: int
    modes: int
    parameters: list[int]

    @property
    def first_mode(self) -> int:
        return self.modes % 10

    @property
    def second_mode(self) -> int:
        return self.modes // 10

    @property
    def first_value(self) -> int:
        return self._value_of(self.parameters[0], self.first_mode)

    @property
    def second_value(self) -> int:
        return self._value_of(self.parameters[1], self.second_mode)

    @property
    def destination(self) -> int:
        return self.parameters[-1]

    def _value_of(self, parameter: int, mode: int) -> int:
        return parameter if mode == IMMEDIATE else self.memory.value_at(parameter)


@dataclass(frozen=True, slots=True)
class Operation:
    size: int
    run: Callable[[Computer, Instruction], None]


def read_program(puzzle_input: str) -> Program:
    return [int(number) for number in puzzle_input.split(",")]


ARITHMETIC_LOGIC_UNIT: Final = {
    ADD: add,
    MULT: mul,
    LT: lt,
    EQ: eq,
}

INSTRUCTION_SET: Final = {
    ADD: Operation(size=4, run=Computer.calculate),
    MULT: Operation(size=4, run=Computer.calculate),
    IN: Operation(size=2, run=Computer.save_input),
    OUT: Operation(size=2, run=Computer.output),
    JNZ: Operation(size=3, run=Computer.jump_if_not_zero),
    JZ: Operation(size=3, run=Computer.jump_if_zero),
    LT: Operation(size=4, run=Computer.calculate),
    EQ: Operation(size=4, run=Computer.calculate),
}
