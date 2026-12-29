from collections import deque


def closest_carrot(grid, starting_row, starting_col):
    visited = {(starting_row, starting_col)}
    queue = deque([(starting_row, starting_col, 0)])
    deltas = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    while queue:
        row, col, distance = queue.popleft()

        if grid[row][col] == "C":
            return distance

        for delta in deltas:
            row_delta, col_delta = delta
            row_neighbor = row + row_delta
            col_neighbor = col + col_delta
            pos = (row_neighbor, col_neighbor)
            row_inbounds = 0 <= row_neighbor < len(grid)
            col_inbounds = 0 <= col_neighbor < len(grid[0])
            if (
                col_inbounds
                and row_inbounds
                and pos not in visited
                and grid[row_neighbor][col_neighbor] != "X"
            ):
                visited.add(pos)
                queue.append((row_neighbor, col_neighbor, distance + 1))

    return -1


# Test cases
grid = [
    ["O", "O", "O", "O", "O"],
    ["O", "X", "O", "O", "O"],
    ["O", "X", "X", "O", "O"],
    ["O", "X", "C", "O", "O"],
    ["O", "X", "X", "O", "O"],
    ["C", "O", "O", "O", "O"],
]

print(closest_carrot(grid, 1, 2))  # -> 4

grid = [
    ["O", "O", "X", "X", "X"],
    ["O", "X", "X", "X", "C"],
    ["O", "X", "O", "X", "X"],
    ["O", "O", "O", "O", "O"],
    ["O", "X", "X", "X", "X"],
    ["O", "O", "O", "O", "O"],
    ["O", "O", "C", "O", "O"],
    ["O", "O", "O", "O", "O"],
]

print(closest_carrot(grid, 3, 4))  # -> 9
