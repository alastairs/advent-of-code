from year_2019.day_03 import distance_to_closest_intersection


def test_wires_that_cross_once_give_the_distance_to_that_intersection() -> None:
    """
    .|.
    +X-
    o+.
    """
    assert distance_to_closest_intersection("U1,R2", "R1,U2") == 1 + 1
