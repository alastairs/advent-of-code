# Notebook

## Test list

Behaviours we know we'll need to test. This is a pool, not a queue.

### 2019 day 1

- The total is the sum of the fuel for each module, worked out separately. Deferred because the
  only test of the total has no modules, so a fixed 0 passes. The lint exceptions on `masses` go when
  this is done.
- The answer comes from a list of module masses in the puzzle input. Deferred because the first test
  passes the mass in directly.

## Deferred work

- **2019 day 1:** what fuel does a module with a mass under 6 need? The formula gives a negative
  number. Deferred because part 1 doesn't say, and its examples are all larger.
