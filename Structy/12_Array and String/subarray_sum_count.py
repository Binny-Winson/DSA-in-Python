# Write a function, subarray_sum_count, that takes in an list of numbers and a targetSum. The function should return
# the number of subarrays that sum to the given target.

# A subarray is a consecutive series of one or more elements of the list.


# n = length of numbers
# Time: O(n^2)
# Space: O(n)


def subarray_sum_count(numbers, target_sum):
    num_of_subarray = 0
    for i in range(len(numbers)):
        sum = 0
        for j in range(i, len(numbers)):
            sum += numbers[j]
            if sum == target_sum:
                num_of_subarray += 1
    return num_of_subarray


# Test cases
print(subarray_sum_count([1, 3, 1, 4, -2, 3], 5))  # -> 3
print(subarray_sum_count([1, 3, 1, 4, 3], 5))  # -> 2
print(subarray_sum_count([1, 3, 1, 4, 3], 2))  # -> 0
print(subarray_sum_count([1, 3, 1, 4, 3], 8))  # -> 2
print(subarray_sum_count([1, 1, 1, 1], 2))  # -> 3
print(subarray_sum_count([-2, 1, 1, 1, -1, 1, 1, 1, 1], 3))  # -> 8
