def fuel_for(mass: int) -> int:
    return mass // 3 - 2


def total_fuel_for(masses: list[int]) -> int:
    return fuel_for(masses[0]) if masses else 0
