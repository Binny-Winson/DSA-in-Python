# Write a function, running_sum, that takes in a list of numbers. The function should return a new list of the same
# length where each element contains the running sum up to that index of the original list.

# n = length of list
# Time: O(n)
# Space: O(n)


def running_sum(numbers):
    new_num_list = []
    sum = 0
    for num in numbers:
        sum += num
        new_num_list.append(sum)
    return new_num_list


print(running_sum([4, 2, 1, 6, 3, 6]))  # -> [ 4, 6, 7, 13, 16, 22 ]
print(running_sum([10, 5, -2, 1, 1]))  # -> [ 10, 15, 13, 14, 15 ]
print(running_sum([12, 88, 0, -50, 30, 2]))  # -> [ 12, 100, 100, 50, 80, 82 ]
print(running_sum([2]))  # -> [ 2 ]
print(running_sum([]))  # -> [ ]
