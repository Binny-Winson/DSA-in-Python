def find_subarray_sum(nums, target):
    window_sum = 0
    start = 0
    for end in range(len(nums)):
        window_sum += nums[end]
        while window_sum > target:
            window_sum -= nums[start]
            start += 1
        if window_sum == target:
            return (start, end)


# test_00
print(find_subarray_sum([1, 2, 3, 7, 5], 12))  # -> [1, 3] ([2, 3, 7])

# test_01
print(
    find_subarray_sum([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 15)
)  # -> [0, 4] ([1, 2, 3, 4, 5])

# test_02
print(find_subarray_sum([3, 1, 4, 9, 2, 1, 7], 10))  # -> [4, 6] ([2, 1, 7])

# test_03
print(find_subarray_sum([3, 1, 4, 9, 2, 1, 7], 11))  # -> [3, 4] ([9, 2])
