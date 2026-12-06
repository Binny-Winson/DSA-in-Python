def min_island(grid):
    visited = set()
    min_size = float("inf")  # Start with infinity so any real island size is smaller

    for r in range(len(grid)):
        for c in range(len(grid[0])):
            size = explore(grid, r, c, visited)
            # Only update min_size if we actually found a new island (size > 0)
            if 0 < size < min_size:
                min_size = size

    return min_size


def explore(grid, r, c, visited):
    # 1. Check all 4 grid boundaries
    row_inbounds = 0 <= r < len(grid)
    col_inbounds = 0 <= c < len(grid[0])

    if not row_inbounds or not col_inbounds:
        return 0

    # 2. Ignore water cells
    if grid[r][c] == "W":
        return 0

    # 3. Ignore already-visited land cells
    pos = (r, c)
    if pos in visited:
        return 0

    # Mark cell as visited
    visited.add(pos)

    # 4. Count this cell (1) + the sizes of all 4 adjacent directions
    size = 1

    size += explore(grid, r + 1, c, visited)
    size += explore(grid, r - 1, c, visited)
    size += explore(grid, r, c + 1, visited)
    size += explore(grid, r, c - 1, visited)

    return size


# Example Usage (Islands of size 2, 4, and 3 -> minimum is 2)
grid_0 = [
    ["W", "L", "W", "W", "W"],
    ["W", "L", "W", "W", "W"],
    ["W", "W", "W", "L", "W"],
    ["W", "W", "L", "L", "W"],
    ["L", "W", "W", "L", "L"],
    ["L", "L", "W", "W", "W"],
]

grid_1 = [
    ["L", "W", "W", "L", "W"],
    ["L", "W", "W", "L", "L"],
    ["W", "L", "W", "L", "W"],
    ["W", "W", "W", "W", "W"],
    ["W", "W", "L", "L", "L"],
]

grid_2 = [
    ["L", "L", "L"],
    ["L", "L", "L"],
    ["L", "L", "L"],
]

grid_3 = [["W", "W"], ["L", "L"], ["W", "W"], ["W", "L"]]


print(min_island(grid_0))  # Output: 2
print(min_island(grid_1))  # Output: 1
print(min_island(grid_2))  # Output: 9
print(min_island(grid_3))  # Output: 1
