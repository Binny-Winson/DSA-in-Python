# Main function to count how many separate connected islands exist in the graph
def connected_components_count(graph):
    # Create an empty set to remember every node we have already seen across the entire graph
    visited = set()
    # Initialize a counter to keep track of the number of separate components
    count = 0

    # Loop through every single node key in the graph dictionary
    for node in graph:
        # Try to explore a new island starting from 'node'
        # If 'explore' returns True, 'node' was unvisited, meaning we found a brand-new component
        if explore(graph, node, visited):
            # Increment the component counter by 1
            count += 1

    # Return the total number of separate connected components found
    return count


# Helper function (DFS) that visits all nodes connected to 'current'
def explore(graph, current, visited):
    # Base case: if 'current' is already in 'visited', stop immediately
    # Return False so the main loop knows this node belonged to an already-counted component
    if current in visited:
        return False

    # Mark the current node as visited so we never process it again (prevents infinite loops)
    visited.add(current)

    # Loop through all direct neighbors connected to the current node
    for neighbour in graph[current]:
        # Recursively visit each neighbor (and its neighbors) to mark the whole island as visited
        # Note: We ignore the True/False return values of these recursive calls because we only
        # care about filling up the 'visited' set for the entire connected group
        explore(graph, neighbour, visited)

    # Once every reachable neighbor in this component has been visited, return True to the main loop
    return True
