from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Layer:
    digits: str

    @property
    def checksum(self) -> int:
        return self.digits.count("1") * self.digits.count("2")


def layer_with_fewest_zeros(layers: list[Layer]) -> Layer:
    if not layers:
        message = "No layers"
        raise ValueError(message)
    return min(layers, key=lambda layer: layer.digits.count("0"))
