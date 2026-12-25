from year_2019.day_06 import number_of_orbits_by


def test_com_orbits_nothing() -> None:
    assert number_of_orbits_by("COM", {"B": "COM"}) == 0


def test_an_object_orbiting_com_has_one_orbit() -> None:
    assert number_of_orbits_by("B", {"B": "COM"}) == 1
