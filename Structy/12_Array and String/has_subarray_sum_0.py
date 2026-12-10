# Write a function, has_subarray_sum, that takes in an list of numbers and a target_sum. The function should return
# a boolean indicating whether or not there exists a subarray of numbers that sums to the given target.

# A subarray is a consecutive series of one or more elements of the list.

# n = length of numbers
# Time: O(n^2)
# Space: O(1)


def has_subarray_sum(numbers, target_sum):
    for i in range(len(numbers)):
        sum = 0
        for j in range(i, len(numbers)):
            sum += numbers[j]
            if sum == target_sum:
                return True
    return False


print(has_subarray_sum([1, 3, 1, 4, 3], 8))  # -> True
print(has_subarray_sum([1, 3, 1, 4, 3], 2)) # -> False
print(has_subarray_sum([1, 3, 1, 1, 3], 2)) # -> True
print(has_subarray_sum([5], 5)) # -> True
print(has_subarray_sum([4, 2, 5, 1, 5, -2, 8], 9)) # -> True
print(has_subarray_sum([4, 2, 5, 1, 5, -2, 8], 10)) # -> False
print(has_subarray_sum([1, 1, 1, 1, 1, 1, 1, 1, 1], 9)) # -> True
print(has_subarray_sum([1, 1, 1, 1, 1, 1, 1, 1, 1], 10)) # -> False

