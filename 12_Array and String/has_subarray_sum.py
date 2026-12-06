def has_subarray_sum(numbers, target_sum):
    for i in range(len(numbers)):
        sum = 0
        for j in range(i, len(numbers)):
            sum += numbers[j]
            if sum == target_sum:
                return True
    return False


print(has_subarray_sum([1, 3, 1, 4, 3], 8))  # -> True
