def shortest_path(edges, start, target):
    graph = build_graph(edges)
    return _shortest_path(graph, start, target)


def _shortest_path(graph, start, target):
    if start == target:
        return 0

    visited = {start}
    queue = [(start, 0)]

    while queue:
        current, distance = queue.pop(0)

        for neighbour in graph[current]:
            if neighbour == target:
                return distance + 1
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append((neighbour, distance + 1))
    return -1


def build_graph(edges):
    graph = {}

    for a, b in edges:
        graph.setdefault(a, []).append(b)
        graph.setdefault(b, []).append(a)

    return graph


edges = [["w", "x"], ["x", "y"], ["z", "y"], ["z", "v"], ["w", "v"]]


print(shortest_path(edges, "w", "z"))  # Output: 2
print(shortest_path(edges, "w", "a"))  # Output: -1
