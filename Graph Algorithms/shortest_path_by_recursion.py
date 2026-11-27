def shortest_path(edges, node_a, node_b):
    graph = build_graph(edges)
    visited = {node_a}
    queue = [(node_a, 0)]
    return _bfs_recursive(graph, node_b, queue, visited)


def _bfs_recursive(graph, target, queue, visited):
    if not queue:  # Base case 1: Queue is empty, meaning target is unreachable
        return -1

    current, distance = queue.pop(0)

    if (
        current == target
    ):  # Base case 2: Found the target! Guaranteed to be the shortest distance
        return distance

    for neighbour in graph.get(current, []):
        if neighbour not in visited:
            visited.add(neighbour)
            queue.append((neighbour, distance + 1))

    return _bfs_recursive(graph, target, queue, visited)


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
