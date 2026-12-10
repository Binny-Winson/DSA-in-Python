def largest_component(graph):
    visited = set()

    longest = 0

    for node in graph:
        size = explore_size(graph, node, visited)
        longest = max(longest, size)

    return longest


def explore_size(graph, current, visited):
    if current in visited():
        return 0

    visited.add(current)

    size = 1  # Start counting with 1 (for the 'current' node itself, i.e. the first graph key)

    for neighbour in graph[current]:
        size += explore_size(graph, neighbour, visited)

    return size
