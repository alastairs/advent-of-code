import sys
from collections import Counter
from itertools import pairwise
from typing import Final
lazy from collections.abc import Callable

PASSWORD_LENGTH: Final = 6
DOUBLE: Final = 2


def number_of_passwords_between(lowest: int, highest: int, criteria: Callable[[int], bool]) -> int:
    return sum(criteria(password) for password in range(lowest, highest + 1))


def meets_criteria(password: int) -> bool:
    digits = str(password)
    return all([
        len(digits) == PASSWORD_LENGTH,
        _never_decrease(digits),
        _have_a_double(digits),
    ])


def meets_all_criteria(password: int) -> bool:
    return meets_criteria(password) and _have_a_double_on_its_own(str(password))


def _never_decrease(digits: str) -> bool:
    return list(digits) == sorted(digits)


def _have_a_double(digits: str) -> bool:
    return any(left == right for left, right in pairwise(digits))


def _have_a_double_on_its_own(digits: str) -> bool:
    return DOUBLE in Counter(digits).values()


if __name__ == "__main__":
    lowest_password, highest_password = (int(end) for end in sys.stdin.read().split("-"))
    print(  # ruff: ignore[print]
        number_of_passwords_between(lowest_password, highest_password, meets_criteria)
    )
    print(  # ruff: ignore[print]
        number_of_passwords_between(lowest_password, highest_password, meets_all_criteria)
    )
