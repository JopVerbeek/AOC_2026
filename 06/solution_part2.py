from collections import deque
from solution import graph

targets = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}


def bfs(graph, start):
    dist = {start: 0}
    q = deque([start])
    while q:
        n = q.popleft()
        for m in graph[n]:
            if m not in dist:
                dist[m] = dist[n] + 1
                q.append(m)
    return dist


dists = {k: bfs(graph, k) for k in targets}
pos = dict(targets)
occupied = {p: n for n, p in pos.items()}
STEPS = [(1, 0), (-1, 0), (0, 1), (0, -1)]


def candidates(v):
    cands = None
    for u in graph[v]:
        if u in pos:
            ux, uy = pos[u]
            c = {(ux + dx, uy + dy) for dx, dy in STEPS}
            cands = c if cands is None else cands & c
    if cands is None:
        return set()
    return {
        (x, y)
        for x, y in cands
        if (x, y) not in occupied
        and all(abs(x - tx) + abs(y - ty) == dists[k][v] for k, (tx, ty) in targets.items())
    }


changed = True
while changed:
    changed = False
    for v in list(graph):
        if v in pos:
            continue
        c = candidates(v)
        if len(c) == 1:
            p = c.pop()
            pos[v] = p
            occupied[p] = v
            changed = True

print(pos.get("2026"))

