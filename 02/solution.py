from collections import Counter

with open("input.txt") as f:
    instructions = f.read()

def optimize(plan):
    opt_seq = "rvbgyo"
    instr_counts = Counter(plan)
    new_plan = ""
    for letter in opt_seq:
        new_plan += letter * instr_counts[letter]

    return new_plan

way = "roygbv"
path_length = 0
current_pos = 0
for instr in optimize(instructions):
    target_i = way.index(instr)
    if current_pos < target_i:
        step_length = target_i - current_pos
    elif current_pos == target_i:
        step_length = len(way)
    else:
        step_length = len(way) + target_i - current_pos
    path_length += step_length
    current_pos = target_i

print(path_length)