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
            neighbour_row = row + row_delta
            neighbour_col = col + col_delta
            pos = (neighbour_row, neighbour_col)
            row_inbounds = 0 <= neighbour_row < len(grid)
            col_inbounds = 0 <= neighbour_col < len(grid[0])
            if (
                row_inbounds
                and col_inbounds
                and pos not in visited
                and grid[neighbour_row][neighbour_col] != "X"
            ):
                visited.add(pos)
                queue.append((neighbour_row, neighbour_col, distance + 1))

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
