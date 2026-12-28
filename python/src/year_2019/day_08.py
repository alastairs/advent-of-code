def checksum_of(layer: str) -> int:
    return layer.count("1") * layer.count("2")
