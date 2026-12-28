from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Layer:
    digits: str

    @property
    def checksum(self) -> int:
        return self.digits.count("1") * self.digits.count("2")
