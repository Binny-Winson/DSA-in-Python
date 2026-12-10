from collections import deque


def merge_sort(nums):
    if len(nums) <= 1:
        return nums
    mid = len(nums) // 2
    left_sorted = merge_sort(nums[:mid])
    right_sorted = merge_sort(nums[mid:])

    return merge(left_sorted, right_sorted)


def merge(left, right):
    left = deque(left)
    right = deque(right)

    merged = []
    while left and right:
        if left[0] <= right[0]:
            merged.append(left.popleft())
        else:
            merged.append(right.popleft())
    merged.extend(left)     # or merged += list --> behaving almost identically to merged.extend(list)
    merged.extend(right)
    return merged


# Test cases

numbers = [10, 4, 42, 5, 8, 100, 5, 6, 12, 40]
print(merge_sort(numbers))
# -> [ 4, 5, 5, 6, 8, 10, 12, 40, 42, 100 ]