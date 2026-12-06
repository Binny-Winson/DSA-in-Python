edges = [["w", "x"], ["x", "y"], ["z", "y"], ["z", "v"], ["w", "v"]]


def build_undirected_graph(edges):
    graph = {}

    for a, b in edges:
        if a not in graph:
            graph[a] = []
        if b not in graph:
            graph[b] = []
        graph[a].append(b)
        graph[b].append(a)

    return graph


print(build_undirected_graph(edges))


# Cleaner Shortcut Using collections.defaultdict
# defaultdict(list) automatically initializes an empty list [] the first time you access a missing key,
# cutting the code in half:

"""
from collections import defaultdict


def build_undirected_graph(edges):
    graph = defaultdict(list)

    for a, b in edges:
        graph[a].append(b)
        graph[b].append(a)

    return graph
"""
