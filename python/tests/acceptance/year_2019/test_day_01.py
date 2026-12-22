from io import StringIO
from runpy import run_path
from typing import Final

import pytest

from year_2019 import day_01

EXAMPLE_INPUT: Final = "12\n1969\n100756\n"


@pytest.fixture
def answers(monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> list[str]:
    monkeypatch.setattr("sys.stdin", StringIO(EXAMPLE_INPUT))
    _ = run_path(day_01.__file__, run_name="__main__")
    return capsys.readouterr().out.splitlines()


def test_running_day_1_prints_the_total_fuel_for_its_input(answers: list[str]) -> None:
    assert answers[0] == "34239"


def test_running_day_1_then_prints_the_total_including_fuel_for_the_fuel(
    answers: list[str],
) -> None:
    assert answers[1:] == ["51314"]
