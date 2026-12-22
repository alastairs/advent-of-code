# Notebook

## Test list

Behaviours we know we'll need to test. This is a pool, not a queue.

### 2019 day 1

Reading the masses from the puzzle input, which has one mass on each line:

- One: an input with a single line has a single mass. Deferred because the only test so far has an
  empty input, so a fixed empty list passes. The lint exceptions on `puzzle_input` go when this is
  done.
- Many: an input with three lines has three masses, in the same order. Deferred until one line can be
  read.
- Lots: the time to read the masses grows in step with the number of lines. Deferred until many lines
  can be read.
- Oops: what happens when a line isn't a number. Deferred until lines are read at all.

Then:

- The answer to part 1 is the total fuel for the masses in the real puzzle input. Deferred until the
  masses can be read, and because the input needs a login.

## Deferred work

- **2019 day 1:** what fuel does a module with a mass under 6 need? The formula gives a negative
  number. Deferred because part 1 doesn't say, and its examples are all larger.
