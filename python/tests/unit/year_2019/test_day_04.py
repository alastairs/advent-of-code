import pytest

from year_2019.day_04 import meets_all_criteria, meets_criteria, number_of_passwords_between


def test_a_password_with_a_double_that_never_decreases_meets_the_criteria() -> None:
    assert meets_criteria(111111)


def test_a_password_with_a_decreasing_pair_of_digits_does_not_meet_the_criteria() -> None:
    assert not meets_criteria(223450)


def test_a_password_without_six_digits_does_not_meet_the_criteria() -> None:
    assert not meets_criteria(11111)


def test_a_password_with_no_double_does_not_meet_the_criteria() -> None:
    assert not meets_criteria(123789)


def test_a_double_can_be_anywhere_in_the_password() -> None:
    assert meets_criteria(122345)


def test_the_passwords_in_a_range_include_both_ends() -> None:
    assert number_of_passwords_between(111111, 111123, meets_criteria) == 11


def test_a_range_can_have_no_passwords_in_it() -> None:
    assert number_of_passwords_between(123789, 123790, meets_criteria) == 0


def test_a_password_whose_repeated_digits_are_all_doubles_meets_all_criteria() -> None:
    assert meets_all_criteria(112233)


def test_a_double_in_a_larger_group_does_not_meet_all_criteria() -> None:
    assert not meets_all_criteria(123444)


def test_a_larger_group_is_allowed_beside_a_double() -> None:
    assert meets_all_criteria(111122)


@pytest.mark.parametrize(
    "password",
    [
        pytest.param(223450, id="decreasing"),
        pytest.param(11, id="not six digits"),
        pytest.param(123789, id="no double"),
    ],
)
def test_the_earlier_criteria_still_apply(password: int) -> None:
    assert not meets_all_criteria(password)


def test_the_passwords_in_a_range_can_be_counted_by_all_criteria() -> None:
    assert number_of_passwords_between(111111, 111123, meets_all_criteria) == 1
