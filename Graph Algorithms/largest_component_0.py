# Main function to find the size of the largest connected component
def largest_component(graph):
    # Track all visited nodes across the entire graph
    visited = set()
    # Keep track of the largest island size found so far
    longest = 0

    # Check every node in the graph
    for node in graph:
        # Calculate the total number of nodes in the component starting at 'node'
        size = explore_size(graph, node, visited)
        # Update 'longest' if this component is bigger than our previous record
        if size > longest:
            longest = size

    return longest


# Helper function (DFS) that counts and returns the number of nodes in a component
def explore_size(graph, current, visited):
    # Base case: if already visited, contribute 0 to the node count
    if current in visited:
        return 0

    # Mark this node as visited so we don't count it twice
    visited.add(current)

    # Start counting with 1 (for the 'current' node itself)
    size = 1

    # Loop through all neighbors and add their subgraph sizes to our total
    for neighbour in graph[current]:
        size += explore_size(graph, neighbour, visited)

    # Return the total size of this connected component
    return size
