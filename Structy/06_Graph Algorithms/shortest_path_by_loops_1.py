from collections import deque


def shortest_path(edges, start, target):
    graph = build_graph(edges)
    return _shortest_path(graph, start, target)


def _shortest_path(graph, start, target):
    if start == target:
        return 0

    visited = {start}
    queue = deque([(start, 0)])

    while queue:
        current, distance = queue.popleft()

        for neighbour in graph.get(current, []):
            if neighbour == target:
                return distance + 1
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append((neighbour, distance + 1))

    return -1  # if target not reachable


def build_graph(edges):
    graph = {}

    for a, b in edges:
        if a not in graph:
            graph[a] = []
        if b not in graph:
            graph[b] = []
        graph[a].append(b)
        graph[b].append(a)

    return graph


# Example Usage
edges = [["w", "x"], ["x", "y"], ["z", "y"], ["z", "v"], ["w", "v"]]

print(shortest_path(edges, "w", "z"))  # Output: 2
print(shortest_path(edges, "w", "a"))  # Output: -1
