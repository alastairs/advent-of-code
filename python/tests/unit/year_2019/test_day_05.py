from year_2019.day_05 import diagnostic_code_of
from year_2019.intcode import HALT, OUT


def test_the_only_output_is_the_diagnostic_code() -> None:
    assert diagnostic_code_of([OUT, 3, HALT, 7]) == 7


def test_the_last_of_many_outputs_is_the_diagnostic_code() -> None:
    assert diagnostic_code_of([OUT, 5, OUT, 6, HALT, 0, 9]) == 9
