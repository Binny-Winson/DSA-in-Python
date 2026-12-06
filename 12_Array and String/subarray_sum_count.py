def subarray_sum_count(numbers, target_sum):
    num_of_subarray = 0
    for i in range(len(numbers)):
        sum = 0
        for j in range(i, len(numbers)):
            sum += numbers[j]
            if sum == target_sum:
                num_of_subarray += 1
    return num_of_subarray


print(subarray_sum_count([1, 3, 1, 4, -2, 3], 5))  # -> 3
print(subarray_sum_count([1, 3, 1, 4, 3], 5))  # -> 2
