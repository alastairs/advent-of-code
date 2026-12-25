from typing import Final

CENTER_OF_MASS: Final = "COM"


def number_of_orbits_by(name: str, orbit_map: dict[str, str]) -> int:
    orbits = 0
    while name != CENTER_OF_MASS:
        name = orbit_map[name]
        orbits += 1
    return orbits


def total_number_of_orbits(orbit_map: dict[str, str]) -> int:
    return sum(number_of_orbits_by(name, orbit_map) for name in orbit_map)
