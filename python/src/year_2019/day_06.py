def number_of_orbits_by(name: str, orbit_map: dict[str, str]) -> int:
    if name in orbit_map:
        return 1
    return 0
