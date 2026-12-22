from year_2019.day_01 import fuel_required


def test_a_module_of_mass_12_requires_2_fuel() -> None:
    assert fuel_required(mass=12) == 2
