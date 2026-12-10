# Write a function, exclusive_items, that takes in two lists, a,b, as arguments. The function should return a new
# list containing elements that are in either list but not both lists.

# You may assume that each input list does not contain duplicate elements.
# complexity
# Time: O(n+m)
# Space: O(n+m)


def exclusive_items(a, b):
    exclusive_list = a.copy()
    for char in b:
        if char in exclusive_list:
            exclusive_list.remove(char)
        else:
            exclusive_list.append(char)
    return exclusive_list


print(exclusive_items([4, 2, 1, 6], [3, 6, 9, 2, 10]))  # -> [4,1,3,9,10]
print(exclusive_items([2, 4, 6], [4, 2]))  # -> [6]
print(exclusive_items([4, 2, 1], [1, 2, 4, 6]))  # -> [6]
print(exclusive_items([0, 1, 2], [10, 11]))  # -> [0,1,2,10,11]
a = [i for i in range(0, 50000)]
b = [i for i in range(0, 50000)]
print(exclusive_items(a, b))  # -> [ ]
