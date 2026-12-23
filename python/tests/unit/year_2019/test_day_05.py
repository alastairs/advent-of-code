import pytest

from year_2019.day_05 import diagnostic_code_of
from year_2019.intcode import HALT, IN, OUT


def test_the_only_output_is_the_diagnostic_code() -> None:
    assert diagnostic_code_of([OUT, 3, HALT, 7]) == 7


def test_the_last_of_many_outputs_is_the_diagnostic_code() -> None:
    assert diagnostic_code_of([OUT, 5, OUT, 6, HALT, 0, 9]) == 9


def test_a_program_with_no_outputs_is_reported_as_having_no_diagnostic_code() -> None:
    with pytest.raises(ValueError, match="No diagnostic code"):
        _ = diagnostic_code_of([HALT])


def test_the_program_is_given_1_as_its_input() -> None:
    assert diagnostic_code_of([IN, 0, OUT, 0, HALT]) == 1


def test_a_failed_diagnostic_test_is_reported() -> None:
    with pytest.raises(ValueError, match="Diagnostic test failed"):
        _ = diagnostic_code_of([OUT, 5, OUT, 6, HALT, 8, 9])
