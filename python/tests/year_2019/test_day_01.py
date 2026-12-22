import pytest

from year_2019.day_01 import fuel_for


@pytest.mark.parametrize(("mass", "fuel"), [(12, 2), (1969, 654)])
def test_fuel_is_a_third_of_the_mass_rounded_down_less_2(mass: int, fuel: int) -> None:
    assert fuel_for(mass) == fuel
