# intersection with dupes
# Write a function, intersection_with_dupes, that takes in two lists, a,b, as arguments. The function should return
# a new list containing elements that are common to both input lists. The elements in the result should appear as
# many times as they occur in both input lists.

# You can return the result in any order.


def intersection_with_dupes(a, b):
    common = []
    for item in a:
        if item in b and item not in common:
            count_a = a.count(item)
            count_b = b.count(item)
            count = min(count_a, count_b)
            for i in range(count):
                common.append(item)
    return common


# Test cases
print(
    intersection_with_dupes(["a", "b", "c", "b"], ["x", "y", "b", "b"])
)  # -> ["b", "b"]

print(
    intersection_with_dupes(["q", "b", "m", "s", "s", "s"], ["s", "m", "s"])
)  # -> ["m", "s", "s"]

print(intersection_with_dupes(["p", "r", "r", "r"], ["r"]))  # -> ["r"]

print(intersection_with_dupes(
  ["r"], 
  ["p", "r", "r", "r"]
)) # -> ["r"]

print(intersection_with_dupes(
  ["t", "v", "u"], 
  ["g", "e", "d", "f"]
)) # -> [ ]

print(intersection_with_dupes(
  ["a", "a", "a", "a", "a", "a",], 
  ["a", "a", "a", "a"]
)) # -> ["a", "a", "a", "a"]

a = []
b = [] 
for i in range(0, 150000):
  a.append(i)
  b.append(i)

print(intersection_with_dupes(a, b)) # -> [0, 1, 2, ..., 149999]
