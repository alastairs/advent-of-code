def meets_criteria(password: int) -> bool:
    digits = str(password)
    return list(digits) == sorted(digits)
