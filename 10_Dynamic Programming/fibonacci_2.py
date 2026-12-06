from functools import cache

# The main difference between @cache and @lru_cache in Python's functools module is memory management:
# @cache creates an unbounded cache that never evicts old entries, whereas @lru_cache creates a bounded cache
# that discards the Least Recently Used (LRU) items once it reaches its size limit.

# time complexity: O(n)
# Space complexity: O(n)


@cache
def fibonacci(n):
    # if n == 0:
    #     return 0
    # if n == 1:
    #     return 1

    if n <= 1:
        return n

    return fibonacci(n - 2) + fibonacci(n - 1)


print(fibonacci(11))
