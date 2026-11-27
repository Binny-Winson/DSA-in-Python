graph = {"a": ["b", "c"], "b": ["d"], "d": ["f"], "f": [], "c": ["e"], "e": []}


def dfs_recursive(graph, node):
    stack = [node]
    visited = set()

    current = stack.pop()
    print(current)
    visited.add(current)

    for neighbour in graph[current]:
        if neighbour not in visited:
            dfs_recursive(graph, neighbour)


dfs_recursive(graph, "a")
