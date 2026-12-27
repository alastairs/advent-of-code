# Notebook

## Test list

Behaviours we know we'll need to test, in order. Take the next one from the top, and add new ones
wherever they belong.

### 2019 day 7 part 2

- A program carries on from the instruction it was waiting at.
- A program that carries on still has the values it saved before it stopped.
- A program can wait more than once.
- An amplifier's phase setting is only given to its first input instruction.
- An amplifier that is sent another signal carries on, without restarting its program.
- The last amplifier's output signal is sent back to the first amplifier.
- A program that has halted ignores any more inputs.
- A program that has halted can be told apart from one that is waiting.
- The last output signal from the last amplifier is sent to the thrusters once the amplifiers halt.
- Time to send a signal round a feedback loop lots of times grows in step with their number.
- Each phase setting from 5 to 9 is used exactly once in a feedback loop.
- The highest signal from a feedback loop is the largest from any order of the phase settings.
- Running day 7 then prints the highest signal from a feedback loop.

## Deferred work

- Give a program all of its inputs through `Computer.receive`, including the ones it has from the start,
  so that there's one way in. Deferred until the tests for carrying on and waiting more than once pass,
  as every program with inputs would then depend on both.
