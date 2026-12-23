# Notebook

## Test list

Behaviours we know we'll need to test, in order. Take the next one from the top, and add new ones
wherever they belong.

### 2019 day 5 part 1

- Opcode 3 saves whatever input it's given, not always 1.
- Running a program leaves the original unchanged.
- Opcodes 1 and 2 still add and multiply, as they did on day 2.
- An unknown opcode is reported with its position.
- After each instruction, the program moves on by the number of values in that instruction.
- Time to run lots of instructions grows in step with their number.
- A parameter in immediate mode is the value itself, not an address.
- Each parameter has its own mode, and a missing mode is position mode.
- Integers can be negative.
- A diagnostic test that outputs anything but 0 is reported as failed.
- The diagnostic code is the last output before the program halts.
- Running day 5 prints the diagnostic code for system 1. Its acceptance test is waiting.

## Deferred work

Nothing yet.
