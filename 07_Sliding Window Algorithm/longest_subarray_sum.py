def longest_subarray_sum(nums, target):
    start = 0
    window_sum = 0
    longest = 0
    for end in range(len(nums)):
        window_sum += nums[end]
        while window_sum > target:
            window_sum -= nums[start]
            start += 1
        longest = max(end - start + 1, longest)
    return longest


# test_00
print(
    longest_subarray_sum([1, 2, 1, 5, 2, 3, 10, 1, 9, 4, 3, 3, 7], 10)
)  # -> 4 ([2, 1, 5, 2])

# test_01
print(longest_subarray_sum([7, 2, 4, 2, 1], 5))  # -> -1

# test_02
print(longest_subarray_sum([4, 2, 2, 2, 1, 1], 6))  # -> 4 ([2, 2, 1, 1])

# test_03
print(
    longest_subarray_sum([1, 5, 2, 4, 9, 2], 11)
)  # -> 3 ([5, 2, 4] or [9, 2] has len 2)

# test_04
print(longest_subarray_sum([10, 4, 8, 4], 8))  # -> 1 ([8])
