from itertools import product
from math import ceil

with open("test.txt") as f:
    lines = f.read().splitlines()

line_part_2 = "".join(lines)
print(line_part_2)

def solve(barcode):
    code_chars = set(char for char in barcode if char != '?')
    distinct_chars = set(code_chars)
    len_code = len(barcode)
    if len(distinct_chars) <= 1:
        return 1

    for i in range(len(distinct_chars), len_code + 1):
        seqs = [
            "".join(comb)
            for comb in product(distinct_chars, repeat=i)
        ]
        for seq in seqs:
            found = True
            p = ceil(len_code / i)
            new_code = (seq * p)[:len_code]
            for nc, bc in zip(new_code, barcode):
                if bc == "?":
                    continue
                if nc != bc:
                    found = False
                    break

            if found:
               return len(seq)

# c = 0
# for line in lines:
#     c += solve(line)

# print(c)

print(solve(line_part_2))





