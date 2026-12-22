import pytest

from year_2019.day_01 import fuel_for, total_fuel_for


@pytest.mark.parametrize(("mass", "expected_fuel"), [(12, 2), (1969, 654)])
def test_fuel_is_a_third_of_the_mass_rounded_down_less_2(mass: int, expected_fuel: int) -> None:
    assert fuel_for(mass) == expected_fuel


def test_no_modules_require_no_fuel() -> None:
    assert total_fuel_for(masses=[]) == 0


def test_one_module_requires_only_its_own_fuel() -> None:
    assert total_fuel_for(masses=[1969]) == fuel_for(1969)


def test_many_modules_require_the_sum_of_their_fuel() -> None:
    assert total_fuel_for(masses=[12, 1969, 100756]) == (
        fuel_for(12) + fuel_for(1969) + fuel_for(100756)
    )
