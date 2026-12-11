import re
from collections import defaultdict, deque

with open("input.txt") as f:
    lines = f.read().splitlines()


instructions = [
    re.findall(r"[-]?\d+|\b[A-Z]+\b", line)
    for line in lines
]

initial_locations = {}
for instruction in instructions:
    if len(instruction) == 4:
        node = instruction[0]
        dx = int(instruction[1])
        dy = int(instruction[2])
        origin = instruction[3]

        initial_locations[node] = ("relative", dx, dy, origin)

    elif len(instruction) == 3 and any(part.lstrip("-").isdigit() for part in instruction):
        node = instruction[0]
        x = int(instruction[1])
        y = int(instruction[2])

        initial_locations[node] = ("absolute", (x, y))

    else:
        node = instruction[0]
        a = instruction[1]
        b = instruction[2]

        initial_locations[node] = ("between", a, b)


locations = {}
dependents = defaultdict(list)
q = deque()

for node, inst in initial_locations.items():
    kind = inst[0]

    if kind == "absolute":
        locations[node] = inst[1]
        q.append(node)

    if kind == "relative":
        _, dx, dy, origin = inst
        dependents[origin].append(node)

    if kind == "between":
        _, first, second = inst
        dependents[first].append(node)
        dependents[second].append(node)


while q:
    current_node = q.popleft()

    for dependent_node in dependents[current_node]:
        if dependent_node in locations:
            continue

        instruction = initial_locations[dependent_node]
        kind = instruction[0]

        if kind == "relative":
            _, dx, dy, origin = instruction
            x, y = locations[origin]
            locations[dependent_node] = (x + dx, y + dy)

        elif kind == "between":
            _, first, second = instruction

            if first not in locations or second not in locations:
                continue

            fx, fy = locations[first]
            sx, sy = locations[second]

            locations[dependent_node] = (
                (fx + sx) // 2,
                (fy + sy) // 2,
            )

        q.append(dependent_node)


print(locations["SHOVEL"])

# Part 2: nodes can be defined several times and X is never given directly,
# so treat every line as a linear equation (per axis) and solve the system.
# Did not solve this one completely by myself. Used some A to the I.

from fractions import Fraction as F

tokens = instructions
names = {}
for t in tokens:
    for w in t:
        if w.isalpha():
            names.setdefault(w, len(names))
N = len(names)


def solve_axis(axis):
    pivots = {}
    for t in tokens:
        r = [F(0)] * (N + 1)
        if len(t) == 4:
            r[names[t[0]]] += 1
            r[names[t[3]]] -= 1
            r[N] = F(int(t[1 + axis]))
        elif t[1].lstrip("-").isdigit():
            r[names[t[0]]] += 1
            r[N] = F(int(t[1 + axis]))
        else:
            r[names[t[0]]] += 2
            r[names[t[1]]] -= 1
            r[names[t[2]]] -= 1
        for c, pr in pivots.items():
            if r[c]:
                f = r[c]
                r = [a - f * b for a, b in zip(r, pr)]
        c = next((i for i in range(N) if r[i]), None)
        if c is None:
            continue
        f = r[c]
        r = [a / f for a in r]
        for c2, pr in pivots.items():
            if pr[c]:
                g = pr[c]
                pivots[c2] = [a - g * b for a, b in zip(pr, r)]
        pivots[c] = r
    c = names["X"]
    return int(pivots[c][N])


print(solve_axis(0), solve_axis(1))
