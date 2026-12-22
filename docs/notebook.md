# Notebook

## Test list

Behaviours we know we'll need to test. This is a pool, not a queue.

### 2019 day 1

Reading the masses from the puzzle input, which has one mass on each line:

- Lots: the time to read the masses grows in step with the number of lines. Deferred
  because it checks speed, and the answers came first.
- Oops: what happens when a line isn't a number. Deferred because we need to
  decide what should happen.

Then:

- The answer to part 1 is the total fuel for the masses in the real puzzle input. Deferred until the
  masses can be read, and because the input needs a login.

## Deferred work

- **2019 day 1:** what fuel does a module with a mass under 6 need? The formula gives a negative
  number. Deferred because part 1 doesn't say, and its examples are all larger.
