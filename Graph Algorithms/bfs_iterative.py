graph = {"a": ["c", "b"], "b": ["d"], "d": ["f"], "f": [], "c": ["e"], "e": []}
visited = set()


def breadth_first_print(graph, source):
    queue = [source]

    while queue:
        current = queue.pop(0)
        print(current)
        visited.add(current)
        for node in graph[current]:
            if node not in visited:
                queue.append(node)
    return visited


breadth_first_print(graph, "a")
