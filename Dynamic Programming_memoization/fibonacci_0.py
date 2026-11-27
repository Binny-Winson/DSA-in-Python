# Solving fibonacci using function
# Naive recursion for Fibonacci has an exponential time complexity of O(2^n) (or more tightly bounded at O(phi^n)
# approx O(1.618^n) and a linear space complexity of O(n).

# time complexity: O(2^n)
# Space complexity: O(n)


def fibonacci(n):
    if n == 0:
        return 0

    if n == 1:
        return 1

    return fibonacci(n - 2) + fibonacci(n - 1)


print(fibonacci(8))
