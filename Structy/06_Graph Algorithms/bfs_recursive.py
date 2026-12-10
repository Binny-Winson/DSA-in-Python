graph = {"a": ["c", "b"], "b": ["d"], "d": ["f"], "f": [], "c": ["e"], "e": []}


queue = []
visited = set()


def breadth_first_print(graph, source=None):
    if source is not None:
        queue.extend(source)
        visited.add(source)

    if len(queue) == 0:
        return

    current = queue.pop(0)
    print(current)

    for neighbour in graph[current]:
        if neighbour not in visited:
            visited.add(neighbour)
            queue.append(neighbour)
    breadth_first_print(graph)


breadth_first_print(graph, "a")
