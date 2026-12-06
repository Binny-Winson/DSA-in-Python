def exclusive_items(a, b):
    set_a = set(a)
    set_b = set(b)
    result = []
    for char in set_b:
        if char not in set_a:
            result.append(char)
    for char in set_a:
        if char not in set_b:
            result.append(char)
    return result


print(exclusive_items([4, 2, 1, 6], [3, 6, 9, 2, 10]))  # -> [4,1,3,9,10]
print(exclusive_items([2, 4, 6], [4, 2]))  # -> [6]
print(exclusive_items([4, 2, 1], [1, 2, 4, 6]))  # -> [6]
print(exclusive_items([0, 1, 2], [10, 11]))  # -> [0,1,2,10,11]
a = [i for i in range(0, 50000)]
b = [i for i in range(0, 50000)]
print(exclusive_items(a, b))  # -> [ ]
