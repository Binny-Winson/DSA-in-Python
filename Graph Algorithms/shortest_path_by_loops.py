def shortest_path(edges, node_a, node_b):
    
    graph = build_undirected_graph(edges) # Step 1: Convert edge list to an adjacency list

    visited = {node_a}
    queue = [(node_a, 0)] # Step 2: Use a plain list as a FIFO queue storing (node, distance) pairs

    while queue:
        current, distance = queue.pop(0) # Pop from index 0 (the front of the list)

        if current == node_b:
            return distance

        for neighbour in graph.get(current, []):
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append((neighbour, distance + 1))

    # Return -1 if node_b cannot be reached from node_a
    return -1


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


edges = [["w", "x"], ["x", "y"], ["z", "y"], ["z", "v"], ["w", "v"]]


print(shortest_path(edges, "w", "z"))  # Output: 2
print(shortest_path(edges, "w", "a"))  # Output: -1
