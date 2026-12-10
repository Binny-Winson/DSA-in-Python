# n = array items
# Time: O(n)
# Space: O(1)


def pair_product(numbers, target_product):
    previous_products = {}
    for index, num in enumerate(numbers):
        complement = target_product / num
        if complement in previous_products:
            return (previous_products[complement], index)
        previous_products[num] = index


# Test Cases
print(pair_product([3, 2, 5, 4, 1], 8))  # -> (1, 3)
print(pair_product([3, 2, 5, 4, 1], 10))  # -> (1, 2)
print(pair_product([4, 7, 9, 2, 5, 1], 5))  # -> (4, 5)
print(pair_product([4, 7, 9, 2, 5, 1], 35))  # -> (1, 4)
print(pair_product([3, 2, 5, 4, 1], 10))  # -> (1, 2)
print(pair_product([4, 6, 8, 2], 16))  # -> (2, 3)
numbers = [i for i in range(1, 6001)]
print(pair_product(numbers, 35994000))  # -> (5998, 5999)
