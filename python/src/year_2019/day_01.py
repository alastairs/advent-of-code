def fuel_for(mass: int) -> int:
    return mass // 3 - 2


def total_fuel_for(masses: list[int]) -> int:
    return sum(fuel_for(mass) for mass in masses)
