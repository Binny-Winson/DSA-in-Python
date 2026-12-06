import math


def max_subarray_product_size_k(array, k):
    current_product = math.prod(array[:k])
    max_product = current_product

    for i in range(len(array) - k):
        current_product = current_product // array[i]
        current_product = current_product * array[i + k]
        max_product = max(max_product, current_product)

    return max_product


print(max_subarray_product_size_k([4, 2, 1, -9, 8, 2, 3], 3))  # -> 48
print(max_subarray_product_size_k([7, 4, -5, -7, 8, -10, -1], 2))  # -> 35
