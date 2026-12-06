# Optimized solution
# Time complexity: O(n)
# Space complexity: O(1)


# Question:
# Write a function that takes in a list of numbers and a size k as arguments. The function should return the maximum
# sum of subarrays that contain exactly k elements.

# You can assume that k is less than or equal to the length of the input list.


def max_subarray_sum_size_k(nums, k):
    current_sum = sum(nums[:k])
    max_sum = current_sum
    for i in range(0, len(nums) - k):
        current_sum -= nums[i]
        current_sum += nums[i + k]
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
