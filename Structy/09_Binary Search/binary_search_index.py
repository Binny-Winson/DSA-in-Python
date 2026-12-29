# binary search index
# Write a function that takes in a sorted list of numbers and a target. The function should return the index where the
# target can be found within the list. If the target is not found in the list, then return the index where it should
# appear in the sorted order.

# You may assume that the input list contains unique numbers sorted in increasing order.

# Your solution should have a runtime of O(logn).


# n = length of numbers list
# Time: O(logn)
# Space: O(1)


def binary_search_index(nums, target):
    l = 0
    r = len(nums) - 1

    while l <= r:
        mid = (l + r) // 2
        if nums[mid] > target:
            r = mid - 1
        elif nums[mid] < target:
            l = mid + 1
        else:
            return mid
    return l


# Test cases
print(binary_search_index([0, 1, 2, 3, 4, 5, 6, 7, 8], 6))  # -> 6
print(binary_search_index([0, 6, 8, 12, 16, 19, 20, 24, 28], 27))  # -> 8
print(binary_search_index([0, 6, 8, 12, 16, 19, 20, 28], 8))  # -> 2
print(binary_search_index([0, 6, 8, 12, 16, 19, 20, 28], 7))  # -> 2
print(binary_search_index([0, 6, 8, 12, 16, 19, 20, 24, 28], 28))  # -> 8
print(binary_search_index([7, 9], 9))  # -> 1
print(binary_search_index([7, 9], 12))  # -> 2
print(binary_search_index([], 7))  # -> 0
