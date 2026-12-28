from year_2019.day_08 import ones_times_twos


def test_a_layers_check_is_its_number_of_1_digits_times_its_number_of_2_digits() -> None:
    assert ones_times_twos("112223") == 2 * 3
