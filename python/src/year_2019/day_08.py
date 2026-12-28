from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Layer:
    digits: str

    @property
    def checksum(self) -> int:
        return self.number_of("1") * self.number_of("2")

    def number_of(self, digit: str) -> int:
        return self.digits.count(digit)


def layer_with_fewest_zeros(layers: list[Layer]) -> Layer:
    if not layers:
        message = "No layers"
        raise ValueError(message)
    return min(layers, key=lambda layer: layer.digits.count("0"))
