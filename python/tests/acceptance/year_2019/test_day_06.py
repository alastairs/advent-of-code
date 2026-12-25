lazy from collections.abc import Callable

import pytest

from year_2019 import day_06


@pytest.mark.xfail(raises=AssertionError, reason="Day 6 part 1 is not finished")
def test_running_day_6_prints_the_total_number_of_direct_and_indirect_orbits(
    answers_from: Callable[[str, str], list[str]],
) -> None:
    """
            G - H       J - K - L
           /           /
    COM - B - C - D - E - F
                   \\
                    I
    """
    orbit_map = "COM)B\nB)C\nC)D\nD)E\nE)F\nB)G\nG)H\nD)I\nE)J\nJ)K\nK)L\n"
    assert answers_from(day_06.__file__, orbit_map) == ["42"]
