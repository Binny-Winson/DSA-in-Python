import time


def fibonacci(n):
    return _fibonacci(n, {})


def _fibonacci(n, memo):
    if n in memo:
        return memo[n]
    if n == 0:
        return 0
    if n == 1:
        return 1
    memo[n] = _fibonacci(n - 2, memo) + _fibonacci(n - 1, memo)
    return memo[n]


def main():
    start_time = time.perf_counter()
    print(fibonacci(11))
    print(time.perf_counter() - start_time)


main()
