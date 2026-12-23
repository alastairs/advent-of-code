import sys
from itertools import pairwise
from typing import Final

PASSWORD_LENGTH: Final = 6


def number_of_passwords_between(lowest: int, highest: int) -> int:
    return sum(meets_criteria(password) for password in range(lowest, highest + 1))


def meets_criteria(password: int) -> bool:
    digits = str(password)
    return len(digits) == PASSWORD_LENGTH and _never_decrease(digits) and _have_a_double(digits)


def _never_decrease(digits: str) -> bool:
    return list(digits) == sorted(digits)


def _have_a_double(digits: str) -> bool:
    return any(left == right for left, right in pairwise(digits))


if __name__ == "__main__":
    lowest_password, highest_password = sys.stdin.read().split("-")
    print(  # ruff: ignore[print]
        number_of_passwords_between(int(lowest_password), int(highest_password))
    )
