import time


def tribonacci(n):
    return _trib(n, {})


def _trib(n, memo):
    if n in memo:
        return memo[n]
    if n == 0:
        return 0
    if n == 1 or n == 2:
        return 1
    memo[n] = _trib(n - 1, memo) + _trib(n - 2, memo) + _trib(n - 3, memo)
    return memo[n]


def main():
    start_time = time.perf_counter()
    print(tribonacci(15))
    print(time.perf_counter() - start_time)


main()
