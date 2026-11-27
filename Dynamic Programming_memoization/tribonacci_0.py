# Naive recursive Tribonacci has a time complexity of O(3^n) (with a tighter mathematical bound of O(1.839^n)
# and a space complexity of O(n).
import time


def tribonacci(n):
    if n == 0:
        return 0

    if n == 1 or n == 2:
        return 1

    return tribonacci(n - 1) + tribonacci(n - 2) + tribonacci(n - 3)


def main():
    start_time = time.perf_counter()
    print(tribonacci(15))
    print(time.perf_counter() - start_time)


main()
