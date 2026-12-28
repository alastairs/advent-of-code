import pytest

from year_2019.day_08 import checksum_of


@pytest.mark.parametrize(
    ("layer", "checksum"),
    [
        ("112223", 2 * 3),
        ("210111", 4 * 1),
    ],
)
def test_a_layers_checksum_is_its_number_of_1_digits_times_its_number_of_2_digits(
    layer: str, checksum: int
) -> None:
    assert checksum_of(layer) == checksum
