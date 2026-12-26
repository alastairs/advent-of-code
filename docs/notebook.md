# Notebook

## Test list

Behaviours we know we'll need to test, in order. Take the next one from the top, and add new ones
wherever they belong.

### 2019 day 7 part 2

- A feedback loop with no amplifiers sends a signal of 0 to the thrusters.
- The first amplifier in a feedback loop is sent a signal of 0 to start the process.
- A program can wait for an input that hasn't arrived, instead of reporting that it's missing.
- A waiting program has already given the outputs from before it stopped.
- A waiting program saves its next input when it arrives.
- A program carries on from the instruction it was waiting at.
- A program that carries on still has the values it saved before it stopped.
- A program can wait more than once.
- An amplifier's phase setting is only given to its first input instruction.
- An amplifier that is sent another signal carries on, without restarting its program.
- The last amplifier's output signal is sent back to the first amplifier.
- A program that has halted can be told apart from one that is waiting.
- The last output signal from the last amplifier is sent to the thrusters once the amplifiers halt.
- Time to send a signal round a feedback loop lots of times grows in step with their number.
- Each phase setting from 5 to 9 is used exactly once in a feedback loop.
- The highest signal from a feedback loop is the largest from any order of the phase settings.
- Running day 7 then prints the highest signal from a feedback loop.

## Deferred work

Nothing yet.
