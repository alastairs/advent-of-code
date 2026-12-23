# Notebook

## Test list

Behaviours we know we'll need to test. This is a pool, not a queue.

### 2019 day 3 part 1

- Running day 3 prints the distance to the closest intersection. Its acceptance test is waiting for
  the behaviours below.
- A wire's path depends on its moves, each starting where the one before it ended.
- A wire's path can have any number of moves.
- The distance depends on where the wires cross: `U1,R3` and `R2,U2` cross at a distance of 3.
- The closest intersection is the one with the smallest Manhattan distance from the central port.
- The central port doesn't count as an intersection.
- A wire crossing itself doesn't count as an intersection.
- The two wires are read from the puzzle input, one on each line.

## Deferred work

Nothing yet.
