with open("input.txt") as f:
    data = f.read().splitlines()

node_coors = []

G = [[char for char in line] for line in data]
R = len(G)
C = len(G[0])


for r in range(R):
    for c in range(C):
        point = G[r][c]
        if point == "#":
            node_coors.append((r, c))

points = set(node_coors)

count = 0
for x1, y1 in node_coors:
    for x2, y2 in node_coors:
        if (x1, y1) == (x2, y2):
            continue
        dx, dy = x2 - x1, y2 - y1
        if (x2 - dy, y2 + dx) in points and (x1 - dy, y1 + dx) in points:
            count += 1

print(count // 4)
