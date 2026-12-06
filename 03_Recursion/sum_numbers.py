# Write a function sum_numbers_recursive that takes in an array of numbers and returns the sum of all the numbers
# in the array. All elements will be integers. Solve this recursively.

# Number of function calls = O(n+1) = O(n)
# Array slicing time = O(n)
# Since we slice an array of ~size n during each function call, the total time complexity is
# Total Time complexity: O(n^2)

# Space complexity: O(n)
# Number of function calls: O(n)
# Sliced subarray length: O(n)
# Since there are array slices of ~size n created for each function call, the total space complexity is
# Total space complexity: O(n^2)


def sum_numbers_recursive(numbers):
    if len(numbers) == 0:
        return 0
    return numbers[-1] + sum_numbers_recursive(numbers[:-1])


# Test cases
print(sum_numbers_recursive([5, 2, 9, 10]))  # -> 26
print(sum_numbers_recursive([1, -1, 1, -1, 1, -1, 1]))  # -> 1
print(sum_numbers_recursive([]))  # -> 0
print(sum_numbers_recursive([1000, 0, 0, 0, 0, 0, 1]))  # -> 1001
print(sum_numbers_recursive([700, 70, 7]))  # -> 777
print(sum_numbers_recursive([-10, -9, -8, -7, -6, -5, -4, -3, -2, -1]))  # -> -55
print(
    sum_numbers_recursive([0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0])
)  # -> 0
print(
    sum_numbers_recursive(
        [123456789, 12345678, 1234567, 123456, 12345, 1234, 123, 12, 1, 0]
    )
)  # -> 137174205
