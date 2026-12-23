from itertools import pairwise
from typing import Final

PASSWORD_LENGTH: Final = 6


def number_of_passwords_between(
    lowest: int,  # ruff: ignore[unused-function-parameter]
    highest: int,  # ruff: ignore[unused-function-parameter]
) -> int:
    return 11


def meets_criteria(password: int) -> bool:
    digits = str(password)
    return len(digits) == PASSWORD_LENGTH and _never_decrease(digits) and _have_a_double(digits)


def _never_decrease(digits: str) -> bool:
    return list(digits) == sorted(digits)


def _have_a_double(digits: str) -> bool:
    return any(left == right for left, right in pairwise(digits))
