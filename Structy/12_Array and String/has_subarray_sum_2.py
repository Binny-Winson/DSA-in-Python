# n = length of numbers
# Time: O(n)
# Space: O(n)


def has_subarray_sum(numbers, target_sum):
    prefix_sums = [0]
    total = 0
    for num in numbers:
        total += num
        prefix_sums.append(total)

    seen = set()
    for current in prefix_sums:
        complement = current - target_sum
        if complement in seen:
            return True
        seen.add(current)
    return False


# Test cases
print(has_subarray_sum([1, 3, 1, 4, 3], 8))  # -> True
print(has_subarray_sum([1, 3, 1, 4, 3], 2))  # -> False
print(has_subarray_sum([1, 3, 1, 1, 3], 2))  # -> True
print(has_subarray_sum([5], 5))  # -> True
print(has_subarray_sum([4, 2, 5, 1, 5, -2, 8], 9))  # -> True
print(has_subarray_sum([4, 2, 5, 1, 5, -2, 8], 10))  # -> False
print(has_subarray_sum([1, 1, 1, 1, 1, 1, 1, 1, 1], 9))  # -> True
print(has_subarray_sum([1, 1, 1, 1, 1, 1, 1, 1, 1], 10))  # -> False
