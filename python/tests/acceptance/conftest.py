from io import StringIO
from runpy import run_path
lazy from collections.abc import Callable

import pytest


@pytest.fixture
def answers_from(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> Callable[[str, str], list[str]]:
    def run(script: str, puzzle_input: str) -> list[str]:
        monkeypatch.setattr("sys.stdin", StringIO(puzzle_input))
        _ = run_path(script, run_name="__main__")
        return capsys.readouterr().out.splitlines()

    return run
