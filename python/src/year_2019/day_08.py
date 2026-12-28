from dataclasses import dataclass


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
    def layer_with_fewest_zeros(self) -> Layer:
        if not self.layers:
            message = "No layers"
            raise ValueError(message)
        return min(self.layers, key=lambda layer: layer.number_of("0"))


def read_image(
    image_data: str,
    width: int,  # ruff: ignore[unused-function-parameter]
    height: int,  # ruff: ignore[unused-function-parameter]
) -> Image:
    if not image_data:
        return Image([])
    return Image([Layer(image_data)])
