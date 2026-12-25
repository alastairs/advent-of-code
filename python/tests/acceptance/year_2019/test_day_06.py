lazy from collections.abc import Callable

import pytest

from year_2019 import day_06


@pytest.fixture
def answers(answers_from: Callable[[str, str], list[str]]) -> list[str]:
    orbit_map = "COM)B\nB)C\nC)D\nD)E\nE)F\nB)G\nG)H\nD)I\nE)J\nJ)K\nK)L\nK)YOU\nI)SAN\n"
    return answers_from(day_06.__file__, orbit_map)


def test_running_day_6_prints_the_total_number_of_direct_and_indirect_orbits(
    answers: list[str],
) -> None:
    """
                              YOU
                             /
            G - H       J - K - L
           /           /
    COM - B - C - D - E - F
                   \\
                    I - SAN
    """
    assert answers[:1] == ["54"]


def test_running_day_6_then_prints_the_fewest_orbital_transfers_to_reach_santa(
    answers: list[str],
) -> None:
    assert answers[1:] == ["4"]
