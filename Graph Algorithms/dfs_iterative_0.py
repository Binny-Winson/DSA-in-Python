graph = {"a": ["b", "c"], "b": ["d"], "d": ["f"], "f": [], "c": ["e"], "e": []}


def depth_first_print(graph, source):
    stack = [source]

    while stack:
        current = stack.pop()
        print(current)
        stack.extend(graph[current])


depth_first_print(graph, "a")
