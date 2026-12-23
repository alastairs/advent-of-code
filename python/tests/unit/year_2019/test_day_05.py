import pytest

from year_2019.day_05 import outputs_of


def test_a_program_that_only_halts_outputs_nothing() -> None:
    assert outputs_of([99]) == []


@pytest.mark.parametrize(("program", "output"), [([4, 3, 99, 50], 50), ([4, 0, 99], 4)])
def test_opcode_4_outputs_the_value_at_an_address(program: list[int], output: int) -> None:
    assert outputs_of(program) == [output]
