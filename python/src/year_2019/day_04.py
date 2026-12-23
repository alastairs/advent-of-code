def meets_criteria(password: int) -> bool:
    digits = str(password)
    return len(digits) == 6 and list(digits) == sorted(digits)  # ruff: ignore[magic-value-comparison]
