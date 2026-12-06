# Write a function, all_unique, that takes in a list. The function should return a boolean indicating whether or not
# the list contains unique items.


def all_unique(items):
    unique_items = {}
    for item in items:
        if item not in unique_items:
            unique_items[item] = 0
        unique_items[item] += 1
    return all(val < 2 for val in unique_items.values())

# Test cases
print(all_unique(["q", "r", "s", "a"]))  # -> True
print(all_unique(["q", "r", "s", "a", "r", "z"]))  # -> False
print(all_unique(["red", "blue", "yellow", "green", "orange"]))  # -> True
print(all_unique(["cat", "cat", "dog"]))  # -> False
print(all_unique(["a", "u", "t", "u", "m", "n"]))  # -> False
