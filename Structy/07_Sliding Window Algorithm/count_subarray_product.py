def count_subarray_product(nums, target_product):
    product = 1
    start = 0
    subarray_count = 0

    for end, num in enumerate(nums):
        product *= num
        while product >= target_product and start <= end:
            product //= nums[start]
            start += 1
        subarray_count += end - start + 1
    return subarray_count


# Test cases
print(count_subarray_product([2, 4, 3, 10], 31))  # -> 8
print(count_subarray_product([1, 2, 3, 4, 5, 6], 20))  # -> 10
print(count_subarray_product([2, 1, 1, 2, 3, 4, 5, 6], 8))  # -> 17
print(
    count_subarray_product(
        [1, 2, 3, 1, 10, 1, 1, 1, 1, 2, 1, 15, 2, 1, 1, 1, 1, 1, 5, 1], 20
    )
)  # -> 79
print(count_subarray_product([5, 10, 15], 5))  # -> 0
print(count_subarray_product([3, 3, 3], 1))  # -> 0
print(count_subarray_product([4], 1))  # -> 0
