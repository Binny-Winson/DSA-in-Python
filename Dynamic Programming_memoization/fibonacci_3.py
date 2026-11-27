# Using dictionary for memoization
# time complexity: O(n)
# Space complexity: O(n)
import time

fib_series = {0: 0, 1: 1}


def fibonacci(n):
    if n in fib_series:
        return fib_series[n]
    fib_series[n] = fibonacci(n - 2) + fibonacci(n - 1)
    return fib_series[n]


def main():
    print(f"start_time {time.perf_counter()}")
    print(fibonacci(100))
    print(f"end_time {time.perf_counter()}")


main()


# Bonus Tip: Avoid Global State
# Putting fib_series outside the function makes it a global variable, which is fine for quick scripts, but in larger
# projects or coding platforms (like LeetCode), global caches stay alive between test cases and can cause unexpected
# behavior. Wrapping it inside an outer function or class keeps it clean:

"""
def fibonacci(n):
    fib_series = {0: 0, 1: 1}

    def helper(k):
        if k not in fib_series:
            fib_series[k] = helper(k - 2) + helper(k - 1)
        return fib_series[k]

    return helper(n)
"""
