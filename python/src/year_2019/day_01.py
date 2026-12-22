def fuel_to_launch(mass: int) -> int:
    return mass // 3 - 2


def total_fuel_to_launch(masses: list[int]) -> int:
    return sum(fuel_to_launch(mass) for mass in masses)
