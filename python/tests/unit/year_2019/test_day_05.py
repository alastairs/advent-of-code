import pytest

from year_2019.day_05 import diagnostic_code_of
from year_2019.intcode import HALT, IN, OUT
lazy from year_2019.intcode import Program


def test_the_only_output_is_the_diagnostic_code() -> None:
    assert diagnostic_code_of([OUT, 3, HALT, 7]) == 7


def test_the_last_of_many_outputs_is_the_diagnostic_code() -> None:
    assert diagnostic_code_of([OUT, 7, OUT, 8, OUT, 9, HALT, 0, 0, 50]) == 50


def test_a_program_with_no_outputs_is_reported_as_having_no_diagnostic_code() -> None:
    with pytest.raises(ValueError, match="No diagnostic code"):
        _ = diagnostic_code_of([HALT])


def test_the_program_is_given_1_as_its_input() -> None:
    assert diagnostic_code_of([IN, 0, OUT, 0, HALT]) == 1


def test_the_program_can_be_given_5_as_its_input() -> None:
    assert diagnostic_code_of([IN, 0, OUT, 0, HALT], program_input=5) == 5


@pytest.mark.parametrize(
    "program",
    [
        pytest.param([OUT, 9, OUT, 10, OUT, 11, OUT, 12, HALT, 0, 50, 0, 60], id="between passes"),
        pytest.param([OUT, 5, OUT, 6, HALT, -8, 9], id="negative"),
    ],
)
def test_a_failed_diagnostic_test_is_reported(program: Program) -> None:
    with pytest.raises(ValueError, match="Diagnostic test failed"):
        _ = diagnostic_code_of(program)
