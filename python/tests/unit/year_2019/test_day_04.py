from year_2019.day_04 import meets_criteria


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
