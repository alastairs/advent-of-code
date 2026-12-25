def number_of_orbits_by(name: str, orbit_map: dict[str, str]) -> int:
    orbits = 0
    while name in orbit_map:
        name = orbit_map[name]
        orbits += 1
    return orbits
