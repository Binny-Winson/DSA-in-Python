# Time Complexity: O(N + E), where N is the number of nodes and E is the number of edges. Even though there is a
# for loop calling explore, the visited set ensures every node and edge is processed at most once.
# Space Complexity: O(N) to store the visited set and the recursion call stack.


def connected_components_count(graph):
    visited = set()
    count = 0
    for node in graph:
        if explore(graph, node, visited):
            count += 1

    return count


def explore(graph, current, visited):
    if current in visited:
        return False

    visited.add(current)

    for neighbour in graph[current]:
        explore(graph, neighbour, visited)
    return True


graph_0 = {0: [8, 1, 5], 1: [0], 5: [0, 8], 8: [0, 5], 2: [3, 4], 3: [2, 4], 4: [3, 2]}

print(connected_components_count(graph_0))

graph_1 = {0: [1, 5, 8], 1: [0], 5: [0, 8], 8: [0, 5], 2: [3, 4], 3: [2], 4: [2], 6: []}

print(connected_components_count(graph_1))
