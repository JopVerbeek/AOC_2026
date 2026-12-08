with open("input.txt") as f:
    barcode = "".join(f.read().splitlines())


def min_num_instructions(barcode):
    for size in range(1, len(barcode) + 1):
        if all(len(set(barcode[o::size]) - {"?"}) <= 1 for o in range(size)):
            return size


print(min_num_instructions(barcode))
