import re
from collections import deque
from itertools import product

with open("input.txt") as f:
    line = f.read()


def press(value, button, max_value=None):
    if "->" in button:
        source, replacement = button.split("->")
        result = int(str(value).replace(source, replacement))
    elif button == "oct":
        result = int(oct(value)[2:])
    elif button == "bksp":
        result = value // 10
    elif button.startswith("*"):
        result = value * int(button[1:])
    elif button.startswith("/"):
        result = value // int(button[1:])
    elif value == 0:
        result = int(button)
    else:
        result = int(str(value) + button)

    if max_value is not None and result > max_value:
        return value
    return result


options = re.findall(r"\[(.*?)\]", line)

reachable = set()
for button_count in range(4):
    for buttons in product(options, repeat=button_count):
        value = 0
        for button in buttons:
            value = press(value, button)
        reachable.add(value)

print(sum(reachable))

reachable = {0}
pending = deque([0])
while pending:
    value = pending.popleft()
    for button in options:
        next_value = press(value, button, 9999)
        if next_value not in reachable:
            reachable.add(next_value)
            pending.append(next_value)

print(sum(reachable))
