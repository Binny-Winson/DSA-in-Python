def subarray_target_sum_size_k(nums, target, k):
    count = 0
    _sum = sum(nums[:k])
    if _sum == target:
        count += 1
    for i in range(len(nums) - k):
        _sum -= nums[i]
        _sum += nums[i + k]
        if _sum == target:
            count += 1

    return count


print(subarray_target_sum_size_k([2, 3, 2, 2, 3, 1, 3, 8, 5, 0, 2, 4], 7, 3))  # -> 5
print(subarray_target_sum_size_k([2, 3, 2], 7, 3))  # -> 1
print(
    subarray_target_sum_size_k([1, 2, 2, 2, 2, 4, 6, 5, 1, 2, 0, 10, -2, 7], 8, 4)
)  # -> 2

nums = [0] * 50000
# [0,0,0,...]
print(subarray_target_sum_size_k(nums, 1, 5000))  # -> 0
