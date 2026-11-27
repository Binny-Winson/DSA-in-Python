def undirected_path(edges, node_a, node_b):
    graph = build_graph(edges)
    return has_path(graph, node_a, node_b, set())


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


def has_path(graph, src, dest, visited):
    if src == dest:
        return True
    if src in visited:
        return False

    visited.add(src)

    for neighbour in graph.get(src, []):
        if has_path(graph, neighbour, dest, visited):
            return True
    return False


# Example
edges = [["i", "j"], ["k", "i"], ["m", "k"], ["k", "l"], ["o", "n"]]

print(undirected_path(edges, "j", "m"))  # True
print(undirected_path(edges, "k", "o"))  # False
