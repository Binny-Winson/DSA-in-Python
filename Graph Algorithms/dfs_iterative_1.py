graph = {"a": ["b", "c"], "b": ["d"], "d": ["f"], "f": [], "c": ["e"], "e": []}


def depth_first_print(graph, source):
    visited = set()
    stack = [source]

    while stack:
        current = stack.pop()
        print(current)
        visited.add(current)
        for neighbour in graph[current]:
            if neighbour not in visited:
                stack.append(neighbour)


depth_first_print(graph, "a")
