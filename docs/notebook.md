# Notebook

## Test list

Behaviours we know we'll need to test. This is a pool, not a queue.

### 2019 day 1

- Many: the total for three modules is the sum of the fuel for each, worked out separately. Deferred
  because the tests so far have at most one module, so only the first is counted.
- Lots: the time to work out the total doesn't grow faster than the number of modules. Deferred
  because the total doesn't look at every module yet.
- Oops: what happens when a module's mass can't be used, such as a line of the input that isn't a
  number. Deferred because nothing reads the input yet.
- The answer comes from a list of module masses in the puzzle input. Deferred because the first test
  passes the mass in directly.

## Deferred work

- **2019 day 1:** what fuel does a module with a mass under 6 need? The formula gives a negative
  number. Deferred because part 1 doesn't say, and its examples are all larger.
