def intersection(a, b):
    new_list = []
    for char in a:
        if char in b:
            new_list.append(char)
    for char in b:
        if char in a and char not in new_list:
            new_list.append(char)
    return new_list


# Test cases
print(intersection([4, 2, 1, 6], [3, 6, 9, 2, 10]))  # -> [2,6]
print(intersection([2, 4, 6], [4, 2]))  # -> [2,4]
print(intersection([4, 2, 1], [1, 2, 4, 6]))  # -> [1,2,4]
print(intersection([0, 1, 2], [10, 11]))  # -> []
a = [i for i in range(0, 50000)]
b = [i for i in range(0, 50000)]
print(intersection(a, b))  # -> [0,1,2,3,..., 49999]
    