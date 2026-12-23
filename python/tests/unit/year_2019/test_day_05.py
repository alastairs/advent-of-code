from typing import Final

import pytest

from year_2019.day_02 import HALT
from year_2019.day_05 import outputs_of

OUT: Final = 4


def test_a_program_that_only_halts_outputs_nothing() -> None:
    assert outputs_of([HALT]) == []


@pytest.mark.parametrize(("program", "output"), [([OUT, 3, HALT, 50], 50), ([OUT, 0, HALT], OUT)])
def test_opcode_4_outputs_the_value_at_an_address(program: list[int], output: int) -> None:
    assert outputs_of(program) == [output]


def test_many_instructions_run_in_turn() -> None:
    assert outputs_of([OUT, 7, OUT, 8, OUT, 9, HALT, 50, 60, 70]) == [50, 60, 70]
