def intersection_with_dupes(a, b):
    map_a = {}
    map_b = {}
    common = []
    for item in a:
        if item not in map_a:
            map_a[item] = 0
        map_a[item] += 1
    for item in b:
        if item not in map_b:
            map_b[item] = 0
        map_b[item] += 1
    for key, value in map_a.items():
        if key in map_b:
            count = min(value, map_b[key])
            for i in range(count):
                common.append(key)
    return common


# Test cases
print(
    intersection_with_dupes(["a", "b", "c", "b"], ["x", "y", "b", "b"])
)  # -> ["b", "b"]

print(
    intersection_with_dupes(["q", "b", "m", "s", "s", "s"], ["s", "m", "s"])
)  # -> ["m", "s", "s"]

print(intersection_with_dupes(["p", "r", "r", "r"], ["r"]))  # -> ["r"]

print(intersection_with_dupes(["r"], ["p", "r", "r", "r"]))  # -> ["r"]

print(intersection_with_dupes(["t", "v", "u"], ["g", "e", "d", "f"]))  # -> [ ]

print(
    intersection_with_dupes(
        [
            "a",
            "a",
            "a",
            "a",
            "a",
            "a",
        ],
        ["a", "a", "a", "a"],
    )
)  # -> ["a", "a", "a", "a"]

a = []
b = []
for i in range(0, 150000):
    a.append(i)
    b.append(i)

print(intersection_with_dupes(a, b))  # -> [0, 1, 2, ..., 149999]
