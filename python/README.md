# Advent of Code in Python

You need [uv](https://docs.astral.sh/uv/), which installs the right Python version and every tool.

```sh
uv sync
uv run prek install
```

The second command makes Git run every check before each commit.

## Commands

| Task | Command |
| --- | --- |
| Run the tests | `uv run pytest` |
| Run only the unit tests | `uv run pytest tests/unit` |
| Run only the acceptance tests | `uv run pytest tests/acceptance` |
| Solve a puzzle | `PYTHONPATH=src uv run python src/year_2019/day_01.py < inputs/2019/day_01.txt` |
| Run every check | `uv run prek run --all-files` |
| Fix formatting and simple lint problems | `uv run ruff format && uv run ruff check --fix` |

## Checks

- **Ruff** formats the code and applies every lint rule, apart from the few listed with reasons in
  `pyproject.toml`.
- **mypy** (strict) and **basedpyright** (all rules) both check types. They catch different mistakes.
- **pytest** runs the tests in a random order, treats warnings as errors, and requires every line
  and branch of the solutions to be covered.

Save each puzzle input in `inputs/`, for example `inputs/2019/day_01.txt`. Git ignores that folder.
