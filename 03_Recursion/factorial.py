# Write a function, factorial, that takes in a number n and returns the factorial of that number. The factorial of n
# is the product of all the positive numbers less than or equal to n. You must solve this recursively.


def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


# Test cases
print(factorial(3))  # -> 6
print(factorial(6))  # -> 720
print(factorial(18))  # -> 6402373705728000
print(factorial(1))  # -> 1
print(factorial(13))  # -> 6227020800
print(factorial(0))  # -> 1
