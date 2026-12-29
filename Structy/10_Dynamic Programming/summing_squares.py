import math


def summing_squares(n):
    return _summing_squares(n, {})


def _summing_squares(n, memo):
    if n in memo:
        return memo[n]

    if n == 0:
        return 0

    min_squares = float("inf")

    for i in range(1, math.isqrt(n) + 1):
        square = i * i
        num_squares = 1 + _summing_squares(n - square, memo)
        min_squares = min(min_squares, num_squares)
    memo[n] = min_squares
    return memo[n]


# Test cases
print(summing_squares(8))  # -> 2
print(summing_squares(9))  # -> 1
print(summing_squares(12))  # -> 3
print(summing_squares(1))  # -> 1
print(summing_squares(31))  # -> 4
print(summing_squares(50))  # -> 2
print(summing_squares(68))  # -> 2
print(summing_squares(87))  # -> 4
