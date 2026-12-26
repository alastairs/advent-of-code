from functools import partial
from timeit import repeat
from typing import Final
lazy from collections.abc import Callable

SUPER_LINEAR_SLOWDOWN: Final = 30


def slowdown_from_tenfold_input[Items: (str, list[int])](
    process: Callable[[Items], object], items: Items
) -> float:
    def fastest_time_for(count: int) -> float:
        return fastest_time_to(partial(process, items * count))

    return fastest_time_for(1_000) / fastest_time_for(100)


def fastest_time_to(action: Callable[[], object]) -> float:
    timings = repeat(action, number=10, repeat=5)
    return min(timings)
