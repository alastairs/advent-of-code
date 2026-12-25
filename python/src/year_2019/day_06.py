import sys
from typing import Final

type OrbitMap = dict[str, str]

CENTER_OF_MASS: Final = "COM"


def number_of_orbits_by(name: str, orbit_map: OrbitMap) -> int:
    return len(_objects_orbited_by(name, orbit_map))


def _objects_orbited_by(name: str, orbit_map: OrbitMap) -> list[str]:
    orbited: list[str] = []
    while name != CENTER_OF_MASS:
        name = orbit_map[name]
        orbited.append(name)
    return orbited


def total_number_of_orbits(orbit_map: OrbitMap) -> int:
    return sum(number_of_orbits_by(name, orbit_map) for name in orbit_map)


def fewest_transfers_to_santa(orbit_map: OrbitMap) -> int:
    return abs(number_of_orbits_by("YOU", orbit_map) - number_of_orbits_by("SAN", orbit_map))


def read_orbits(puzzle_input: str) -> OrbitMap:
    orbits = (line.split(")") for line in puzzle_input.splitlines())
    return {orbiting: orbited for orbited, orbiting in orbits}


if __name__ == "__main__":
    print(total_number_of_orbits(read_orbits(sys.stdin.read())))  # ruff: ignore[print]
