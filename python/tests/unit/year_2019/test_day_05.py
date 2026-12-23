from year_2019.day_05 import outputs_of


def test_opcode_4_outputs_the_value_at_an_address() -> None:
    assert outputs_of([4, 3, 99, 50]) == [50]
