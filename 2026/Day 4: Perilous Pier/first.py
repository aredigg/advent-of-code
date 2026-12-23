from itertools import product

colors = "roygbv"


def solve(barcode):
    for minimum in range(1, len(barcode) + 1):
        for instruction in product(colors, repeat=minimum):
            if all(
                c == "?" or instruction[n % len(instruction)] == c
                for n, c in enumerate(barcode)
            ):
                valid = "".join(instruction)
                # print(len(valid))
                return len(valid)
    raise ValueError(f"No sequences for {barcode}")


with open("puzzle_input") as barcode_file:
    count = 0
    for barcode in barcode_file:
        count += solve(barcode.strip())
    print(count)
