# binary search
# Write a function, binary_search, that takes in a sorted list of numbers and a target. The function should return
# the index where the target can be found within the list. If the target is not found in the list, then return -1.

# You may assume that the input array contains unique numbers sorted in increasing order.

# Your function must implement the binary search algorithm.

# n = length of numbers array
# Time: O(logn)
# Space: O(1)


def binary_search(numbers, target):
    l = 0
    r = len(numbers) - 1

    while l <= r:
        mid = (l + r) // 2
        if numbers[mid] > target:
            r = mid - 1
        elif numbers[mid] < target:
            l = mid + 1
        else:
            return mid
    return -1


# Test cases
print(binary_search([0, 1, 2, 3, 4, 5, 6, 7, 8], 6))  # -> 6
print(binary_search([0, 6, 8, 12, 16, 19, 20, 24, 28], 27))  # -> -1
print(binary_search([0, 6, 8, 12, 16, 19, 20, 28], 8))  # -> 2
print(binary_search([0, 6, 8, 12, 16, 19, 20, 24, 28], 28))  # -> 8
print(binary_search([7, 9], 7))  # -> 0
print(binary_search([7, 9], 9))  # -> 1
print(binary_search([7, 9], 12))  # -> -1
print(binary_search([7], 7))  # -> 0
print(binary_search([], 7))  # -> -1
