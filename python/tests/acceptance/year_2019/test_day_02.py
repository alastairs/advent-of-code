from io import StringIO
from runpy import run_path
from typing import Final

import pytest

from year_2019 import day_02

EXAMPLE_INPUT: Final = "1,0,0,3,2,1,17,0,1,0,2,0,1,0,18,0,99,100,19684177" + ",0" * 81 + "\n"


@pytest.fixture
def answers(monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> list[str]:
    monkeypatch.setattr("sys.stdin", StringIO(EXAMPLE_INPUT))
    _ = run_path(day_02.__file__, run_name="__main__")
    return capsys.readouterr().out.splitlines()


@pytest.mark.xfail(raises=AssertionError, reason="Day 2 part 1 is not finished")
def test_running_day_2_prints_the_output_for_noun_12_and_verb_2(answers: list[str]) -> None:
    assert answers[:1] == ["19685379"]
