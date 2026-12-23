from typing import Final

PASSWORD_LENGTH: Final = 6


def meets_criteria(password: int) -> bool:
    digits = str(password)
    return (
        len(digits) == PASSWORD_LENGTH and list(digits) == sorted(digits) and digits[0] == digits[1]
    )
