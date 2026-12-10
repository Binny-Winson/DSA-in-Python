# Hash Map Complexity
# n = array length
# Time: O(n)
# Space: O(1)


def pair_sum(numbers, target_sum):
    previous_sums = {}
    for index, num in enumerate(numbers):
        complement = target_sum - num
        if complement in previous_sums:
            return (previous_sums[complement], index)
        previous_sums[num] = index


# test_00
print(pair_sum([3, 2, 5, 4, 1], 8))  # -> (0, 2)

# test_01
print(pair_sum([4, 7, 9, 2, 5, 1], 5))  # -> (0, 5)

# test_02
print(pair_sum([4, 7, 9, 2, 5, 1], 3))  # -> (3, 5)

# test_03
print(pair_sum([1, 6, 7, 2], 13))  # -> (1, 2)

# test_04
print(pair_sum([9, 9], 18))  # -> (0, 1)

# test_05
print(pair_sum([6, 4, 2, 8], 12))  # -> (1, 3)

# test_06
print(pair_sum([5, 4, 1, 4], 8))  # -> (1, 3)

# test_07 (performance test with a large list of 6,000+ numbers)
numbers = [i for i in range(1, 6001)]
print(pair_sum(numbers, 11999))  # -> (5998, 5999)
