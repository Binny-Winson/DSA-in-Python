def has_path(graph, source, dest):
    if source == dest:
        return True
    for neighbour in graph[source]:
        if has_path(graph, neighbour, dest) == True:
            return True

    return False


graph_0 = {"f": ["g", "i"], "g": ["h"], "h": [], "i": ["g", "k"], "j": ["i"], "k": []}

graph_1 = {"f": ["g", "i"], "g": ["h"], "h": [], "i": ["g", "k"], "j": ["i"], "k": []}

graph_2 = {"f": ["g", "i"], "g": ["h"], "h": [], "i": ["g", "k"], "j": ["i"], "k": []}

graph_3 = {
    "v": ["x", "w"],
    "w": [],
    "x": [],
    "y": ["z"],
    "z": [],
}

graph_4 = {
    "v": ["x", "w"],
    "w": [],
    "x": [],
    "y": ["z"],
    "z": [],
}

print(has_path(graph_0, "f", "j"))
print(has_path(graph_1, "f", "k"))
print(has_path(graph_2, "i", "h"))
print(has_path(graph_3, "v", "w"))
print(has_path(graph_4, "v", "z"))
