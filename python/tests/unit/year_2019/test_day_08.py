import pytest

from year_2019.day_08 import ones_times_twos


@pytest.mark.parametrize(
    ("layer", "check"),
    [
        ("112223", 2 * 3),
        ("210111", 4 * 1),
    ],
)
def test_a_layers_check_is_its_number_of_1_digits_times_its_number_of_2_digits(
    layer: str, check: int
) -> None:
    assert ones_times_twos(layer) == check
