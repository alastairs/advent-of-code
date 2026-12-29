from functools import partial

import pytest

from support.timing import SUPER_LINEAR_SLOWDOWN, slowdown_from_tenfold_input
from year_2019.day_08 import BLACK, TRANSPARENT, WHITE, Image, Layer, read_image, shown


@pytest.mark.parametrize(
    ("digits", "checksum"),
    [
        ("112223", 2 * 3),
        ("210111", 4 * 1),
    ],
)
def test_a_layers_checksum_is_its_number_of_1_digits_times_its_number_of_2_digits(
    digits: str, checksum: int
) -> None:
    assert Layer(digits).checksum == checksum


class TestRowsOfALayer:
    def test_no_pixels_make_no_rows(self) -> None:
        assert Layer("").rows(width=2) == []

    def test_pixels_that_fill_one_row_make_one_row(self) -> None:
        assert Layer("01").rows(width=2) == ["01"]

    def test_each_row_starts_where_the_one_before_it_ended(self) -> None:
        assert Layer("011000").rows(width=2) == ["01", "10", "00"]


class TestChecksumOfAnImage:
    def test_no_layers_are_reported(self) -> None:
        with pytest.raises(ValueError, match="No layers"):
            _ = Image([]).checksum

    def test_one_layer_gives_its_own_checksum(self) -> None:
        only_layer = Layer("012234")
        assert Image([only_layer]).checksum == only_layer.checksum

    def test_the_layer_with_the_fewest_0_digits_gives_its_checksum(self) -> None:
        fewest_zeros = Layer("012234")
        image = Image([Layer("001122"), fewest_zeros, Layer("000111")])
        assert image.checksum == fewest_zeros.checksum


class TestDecodingAnImage:
    def test_no_layers_are_reported(self) -> None:
        with pytest.raises(ValueError, match="No layers"):
            _ = Image([]).decoded

    def test_one_layer_decodes_to_itself(self) -> None:
        only_layer = Layer("0110")
        assert Image([only_layer]).decoded == only_layer

    def test_a_transparent_pixel_shows_the_first_one_behind_it_that_is_not(self) -> None:
        image = Image([Layer("2"), Layer("2"), Layer("0"), Layer("1")])
        assert image.decoded == Layer("0")

    def test_a_pixel_that_is_transparent_in_every_layer_stays_transparent(self) -> None:
        image = Image([Layer("2"), Layer("2"), Layer("2")])
        assert image.decoded == Layer("2")

    def test_each_position_is_decoded_separately(self) -> None:
        image = Image([Layer("0222"), Layer("1122"), Layer("2212"), Layer("0000")])
        assert image.decoded == Layer("0110")

    def test_time_for_lots_of_layers_grows_in_step_with_their_number(self) -> None:
        def decode(layers: list[Layer]) -> Layer:
            return Image(layers).decoded

        assert slowdown_from_tenfold_input(decode, [Layer("2")]) < SUPER_LINEAR_SLOWDOWN


class TestReadingAnImage:
    def test_empty_data_has_no_layers(self) -> None:
        assert read_image("", width=3, height=2) == Image([])

    def test_data_that_fills_one_layer_has_one_layer(self) -> None:
        assert read_image("123456", width=3, height=2) == Image([Layer("123456")])

    def test_data_that_stops_partway_through_a_layer_is_reported(self) -> None:
        with pytest.raises(ValueError, match="Incomplete layer"):
            _ = read_image("123456789", width=3, height=2)

    def test_each_layer_starts_where_the_one_before_it_ended(self) -> None:
        layers = [Layer("123456"), Layer("789012"), Layer("345678")]
        assert read_image("123456789012345678", width=3, height=2) == Image(layers)

    def test_the_line_break_at_the_end_is_not_a_pixel(self) -> None:
        assert read_image("123456\n", width=3, height=2) == Image([Layer("123456")])

    def test_time_for_lots_of_layers_grows_in_step_with_their_number(self) -> None:
        read = partial(read_image, width=3, height=2)
        assert slowdown_from_tenfold_input(read, "123456") < SUPER_LINEAR_SLOWDOWN


def test_a_white_pixel_is_shown_as_a_hash() -> None:
    assert shown(WHITE) == "#"


def test_a_black_pixel_is_shown_as_a_space() -> None:
    assert shown(BLACK) == " "


def test_a_pixel_that_is_neither_black_nor_white_cannot_be_shown() -> None:
    with pytest.raises(ValueError, match="No colour for pixel 2"):
        _ = shown(TRANSPARENT)
