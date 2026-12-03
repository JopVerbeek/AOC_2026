with open("input.txt") as f:
    data = f.read().splitlines()

G = [[char for char in line] for line in data]
R = len(G)
C = len(G[0])

counter = 0
for r in range(R - 1):
    for c in range(C - 1):
        point = G[r][c]
        if point == "#":
            i = 1
            while True:
                rr = r + i
                cc = c + i
                if 0 <= rr < R and 0 <= cc < C:
                    right = G[rr][c]
                    down = G[r][cc]
                    diag = G[rr][cc]

                    if right == down == diag == "#":
                        counter += 1

                    i += 1

                else:
                    break

print(counter)