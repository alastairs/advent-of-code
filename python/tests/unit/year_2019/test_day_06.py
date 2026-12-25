import pytest

from year_2019.day_06 import (
    fewest_transfers_to_santa,
    number_of_orbits_by,
    read_orbits,
    total_number_of_orbits,
)


def test_com_orbits_nothing() -> None:
    assert number_of_orbits_by("COM", {"B": "COM"}) == 0


def test_an_object_orbiting_com_has_one_orbit() -> None:
    assert number_of_orbits_by("B", {"B": "COM"}) == 1


def test_an_object_indirectly_orbits_everything_between_it_and_com() -> None:
    """
    COM - B - C - D
    """
    assert number_of_orbits_by("D", {"D": "C", "C": "B", "B": "COM"}) == 3


def test_an_object_whose_orbits_do_not_lead_back_to_com_is_reported() -> None:
    with pytest.raises(KeyError, match="C"):
        _ = number_of_orbits_by("D", {"D": "C", "B": "COM"})


def test_a_map_with_no_orbits_has_a_total_of_0() -> None:
    assert total_number_of_orbits({}) == 0


def test_a_map_with_one_orbit_has_a_total_of_1() -> None:
    assert total_number_of_orbits({"B": "COM"}) == 1


def test_the_total_adds_up_the_orbits_of_every_object_in_the_map() -> None:
    """
    COM - B - C - D
    """
    assert total_number_of_orbits({"D": "C", "C": "B", "B": "COM"}) == 1 + 2 + 3


def test_an_empty_puzzle_input_has_no_orbits() -> None:
    assert read_orbits(puzzle_input="") == {}


def test_the_object_after_the_bracket_orbits_the_one_before_it() -> None:
    assert read_orbits(puzzle_input="AAA)BBB\n") == {"BBB": "AAA"}


def test_each_line_of_the_puzzle_input_is_an_orbit() -> None:
    assert read_orbits(puzzle_input="COM)B\nB)C\nC)D\n") == {"B": "COM", "C": "B", "D": "C"}


def test_reaching_santa_takes_no_transfers_when_already_orbiting_the_same_object() -> None:
    assert fewest_transfers_to_santa({"YOU": "COM", "SAN": "COM"}) == 0


def test_moving_to_the_object_that_yours_orbits_is_a_transfer() -> None:
    r"""
    COM - B - YOU
       \
        SAN
    """
    assert fewest_transfers_to_santa({"B": "COM", "YOU": "B", "SAN": "COM"}) == 1


def test_moving_to_an_object_that_orbits_yours_is_a_transfer() -> None:
    r"""
    COM - B - SAN
       \
        YOU
    """
    assert fewest_transfers_to_santa({"B": "COM", "YOU": "COM", "SAN": "B"}) == 1


def test_santa_can_be_on_another_branch_of_the_map() -> None:
    """
            C - YOU
           /
    COM - B - D - SAN
    """
    orbit_map = {"B": "COM", "C": "B", "D": "B", "YOU": "C", "SAN": "D"}
    assert fewest_transfers_to_santa(orbit_map) == 2
