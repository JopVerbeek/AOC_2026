from collections import Counter
from math import prod

with open("input.txt") as f:
    lines = f.read().splitlines()

ids = list(map(int, [id for id, _ in list(Counter(lines).most_common())]))
print(prod(ids[:3]))
print(prod(ids[-3:]))