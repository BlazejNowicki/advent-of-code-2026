COLORS = "roygbv"

def try_fixed_size(barcode: str, size: int) -> bool:
    part: list[str | None] = [None] * size
    for index, color in enumerate(barcode):
        if color != "?":
            if part[index % size] is None:
                part[index % size] = color
            if part[index % size] != color:
                return False
    return True


def min_instructions(barcode: str) -> int:
    size = 1
    while not try_fixed_size(barcode, size):
        size += 1
    return size

def main():
    with open("input.txt", "r") as f:
        barcode = f.read().replace("\n", "")

    print(min_instructions(barcode))

main()
