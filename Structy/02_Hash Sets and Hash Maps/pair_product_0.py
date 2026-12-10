# Write a function, pair_product, that takes in a list and a target product as arguments. The function should return
# a tuple containing a pair of indices whose elements multiply to the given target. The indices returned must be unique.

# Be sure to return the indices, not the elements themselves.

# There is guaranteed to be one such pair whose product is the target.
# n = array items
# Time: O(n^2)
# Space: O(1)

def pair_product(numbers, target_product):
    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if numbers[i] * numbers[j] == target_product:
                return (i, j)


# Test cases
print(pair_product([3, 2, 5, 4, 1], 8))  # -> (1, 3)
print(pair_product([3, 2, 5, 4, 1], 10))  # -> (1, 2)
print(pair_product([4, 7, 9, 2, 5, 1], 5))  # -> (4, 5)
print(pair_product([4, 7, 9, 2, 5, 1], 35))  # -> (1, 4)
print(pair_product([3, 2, 5, 4, 1], 10))  # -> (1, 2)
print(pair_product([4, 6, 8, 2], 16))  # -> (2, 3)
numbers = [i for i in range(1, 6001)]
print(pair_product(numbers, 35994000))  # -> (5998, 5999)
