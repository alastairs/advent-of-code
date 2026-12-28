import sys
from dataclasses import dataclass
from typing import Final

TRANSPARENT: Final = "2"


@dataclass(frozen=True, slots=True)
class Layer:
    digits: str

    @property
    def checksum(self) -> int:
        return self.number_of("1") * self.number_of("2")

    def number_of(self, digit: str) -> int:
        return self.digits.count(digit)


@dataclass(frozen=True, slots=True)
class Image:
    layers: list[Layer]

    @property
    def checksum(self) -> int:
        return self._layer_with_fewest_zeros.checksum

    @property
    def decoded(self) -> Layer:
        self._require_layers()
        digits = self.layers[0].digits
        for layer in self.layers[1:]:
            digits = "".join(
                behind if front == TRANSPARENT else front
                for front, behind in zip(digits, layer.digits, strict=True)
            )
        return Layer(digits)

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
    return Image([
        Layer(digits[start : start + layer_size]) for start in range(0, len(digits), layer_size)
    ])


if __name__ == "__main__":
    image = read_image(sys.stdin.read(), width=25, height=6)
    print(image.checksum)  # ruff: ignore[print]
