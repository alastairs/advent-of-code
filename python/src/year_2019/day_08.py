import sys
from dataclasses import dataclass
from functools import reduce
from typing import Final

BLACK: Final = "0"
WHITE: Final = "1"
TRANSPARENT: Final = "2"

IMAGE_WIDTH: Final = 25
IMAGE_HEIGHT: Final = 6


@dataclass(frozen=True, slots=True)
class Layer:
    digits: str

    @property
    def checksum(self) -> int:
        return self.number_of("1") * self.number_of("2")

    def number_of(self, digit: str) -> int:
        return self.digits.count(digit)

    def stacked_on(self, behind: Layer) -> Layer:
        return Layer(
            "".join(
                hidden if pixel == TRANSPARENT else pixel
                for pixel, hidden in zip(self.digits, behind.digits, strict=True)
            )
        )

    def rows(self, width: int) -> list[str]:
        return split_every(width, self.digits)


@dataclass(frozen=True, slots=True)
class Image:
    layers: list[Layer]

    @property
    def checksum(self) -> int:
        return self._layer_with_fewest_zeros.checksum

    @property
    def decoded(self) -> Layer:
        self._require_layers()
        return reduce(Layer.stacked_on, self.layers)

    @property
    def _layer_with_fewest_zeros(self) -> Layer:
        self._require_layers()
        return min(self.layers, key=lambda layer: layer.number_of("0"))

    def _require_layers(self) -> None:
        if not self.layers:
            message = "No layers"
            raise ValueError(message)


def read_image(image_data: str, width: int, height: int) -> Image:
    digits = image_data.removesuffix("\n")
    layer_size = width * height
    if len(digits) % layer_size != 0:
        message = "Incomplete layer"
        raise ValueError(message)
    return Image([Layer(pixels) for pixels in split_every(layer_size, digits)])


def split_every(size: int, digits: str) -> list[str]:
    return [digits[start : start + size] for start in range(0, len(digits), size)]


def shown(pixel: str) -> str:
    if pixel == BLACK:
        return " "
    if pixel == WHITE:
        return "#"
    message = f"No colour for pixel {pixel}"
    raise ValueError(message)


if __name__ == "__main__":
    image = read_image(sys.stdin.read(), width=IMAGE_WIDTH, height=IMAGE_HEIGHT)
    print(image.checksum)  # ruff: ignore[print]
    for row in image.decoded.rows(width=IMAGE_WIDTH):
        print("".join(shown(pixel) for pixel in row))  # ruff: ignore[print]
