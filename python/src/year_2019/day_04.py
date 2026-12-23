from itertools import pairwise
from typing import Final

PASSWORD_LENGTH: Final = 6


def meets_criteria(password: int) -> bool:
    digits = str(password)
    return (
        len(digits) == PASSWORD_LENGTH
        and list(digits) == sorted(digits)
        and any(left == right for left, right in pairwise(digits))
    )
