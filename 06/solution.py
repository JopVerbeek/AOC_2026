from collections import defaultdict, deque

with open("input.txt") as f:
    connections = f.read().splitlines()

nodes, connected_nodes = [], []
for connection in connections:
    node, connected = connection.split("-")
    nodes.append(node)
    connected_nodes.append(connected.split(","))


def create_adjacency_dict(nodes, connected_nodes):
    adjacency_dict = defaultdict(list)
    for n, cns in zip(nodes, connected_nodes):
        adjacency_dict[n].extend(cns)
        for cn in cns:
            adjacency_dict[cn].append(n)

    return adjacency_dict

def eccentricity(graph, start):
    distances = {start: 0}
    q = deque([start])

    while q:
        node = q.popleft()
        for neighbour in graph[node]:
            if neighbour not in distances:
                distances[neighbour] = distances[node] + 1
                q.append(neighbour)

    return max(distances.values())

def middle(graph):
    ecs = {node: eccentricity(graph, node) for node in graph}

    return min(ecs, key=ecs.get)

graph = create_adjacency_dict(nodes, connected_nodes)
print(middle(graph))
