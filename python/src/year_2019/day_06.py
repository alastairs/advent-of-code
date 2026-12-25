from typing import Final

type OrbitMap = dict[str, str]

CENTER_OF_MASS: Final = "COM"


def number_of_orbits_by(name: str, orbit_map: OrbitMap) -> int:
    orbits = 0
    while name != CENTER_OF_MASS:
        name = orbit_map[name]
        orbits += 1
    return orbits


def total_number_of_orbits(orbit_map: OrbitMap) -> int:
    return sum(number_of_orbits_by(name, orbit_map) for name in orbit_map)


def orbit_map_in(puzzle_input: str) -> OrbitMap:
    if puzzle_input:
        orbited, orbiting = puzzle_input.strip().split(")")
        return {orbiting: orbited}
    return {}
