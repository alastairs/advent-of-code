# Notebook

## Test list

Behaviours we know we'll need to test, in order. Take the next one from the top, and add new ones
wherever they belong.

### 2019 day 5 part 1

- An unknown opcode is still reported when it's the last number in the program.
- Refactor: move day 5's computer and the opcode names into a module that both days can use, and make
  the final memory available as well as the outputs. Day 5 already repeats day 2's loop, and
  parameter modes would have to be added to both.
- A program that asks for an input it wasn't given: decide what should happen. Day 2 has no input.
- Day 2 runs on the shared computer, so opcodes 3 and 4 are no longer unknown there. Delete its loop,
  and the tests that then check the same behaviour twice.
- Time to run lots of instructions grows in step with their number.
- A parameter in immediate mode is the value itself, not an address.
- Each parameter has its own mode, and a missing mode is position mode.
- Integers can be negative.
- A diagnostic test that outputs anything but 0 is reported as failed.
- The diagnostic code is the last output before the program halts.
- Running day 5 prints the diagnostic code for system 1. Its acceptance test is waiting.

## Deferred work

Nothing yet.
