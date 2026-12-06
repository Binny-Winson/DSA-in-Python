# Naive solution
# Time complexity: O(nk)
# Space complexity: O(1)


def max_subarray_sum_size_k(nums, k):
    max_sum = float("-inf")
    for i in range(0, len(nums) - k + 1):
        current_sum = sum(nums[i : i + k])
        max_sum = max(current_sum, max_sum)
    return max_sum


print(max_subarray_sum_size_k([4, 2, 1, -9, 8, 4, 3], 3))  # -> 15
print(max_subarray_sum_size_k([2, 1, 5, -4, 6], 3))  # -> 8
print(max_subarray_sum_size_k([1, 4, 1, 10, 25, 3, 1, 0, 20], 4))  # -> 40
print(max_subarray_sum_size_k([20, 50, 10, 60, 80, 70], 1))  # -> 80
print(max_subarray_sum_size_k([-4, -18, -2, -5, -9], 2))  # -> -7
nums = [1] * 10000  # [1,1,1,1,...]
print(max_subarray_sum_size_k(nums, 1000))  # -> 1000
nums_2 = [1] * 80000  # [1,1,1,1,...]
print(max_subarray_sum_size_k(nums_2, 5000))  # -> 5000
