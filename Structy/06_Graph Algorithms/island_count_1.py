def island_count(grid):
    visited = set()
    count = 0

    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if explore(grid, r, c, visited):
                count += 1
    return count


def explore(grid, r, c, visited):
    row_inbounds = 0 <= r < len(grid)
    col_inbounds = 0 <= c < len(grid[0])

    if not row_inbounds or not col_inbounds:
        return False

    if grid[r][c] == "W":
        return False

    pos = (r, c)

    if pos in visited:
        return False

    visited.add(pos)

    explore(grid, r + 1, c, visited)
    explore(grid, r - 1, c, visited)
    explore(grid, r, c + 1, visited)
    explore(grid, r, c - 1, visited)

    return True


# Example Usage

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

grid_3 = [
    ["W", "W"],
    ["W", "W"],
    ["W", "W"],
]

print(island_count(grid_0))  # Output: 3
print(island_count(grid_1))  # Output: 4
print(island_count(grid_2))  # Output: 1
print(island_count(grid_3))  # Output: 0
