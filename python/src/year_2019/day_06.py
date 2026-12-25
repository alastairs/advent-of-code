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
    orbited_by_you = set(_objects_orbited_by("YOU", orbit_map))
    orbited_by_santa = set(_objects_orbited_by("SAN", orbit_map))
    return len(orbited_by_you ^ orbited_by_santa)


def read_orbits(puzzle_input: str) -> OrbitMap:
    orbits = (line.split(")") for line in puzzle_input.splitlines())
    return {orbiting: orbited for orbited, orbiting in orbits}


if __name__ == "__main__":
    orbits = read_orbits(sys.stdin.read())
    print(total_number_of_orbits(orbits))  # ruff: ignore[print]
    print(fewest_transfers_to_santa(orbits))  # ruff: ignore[print]
