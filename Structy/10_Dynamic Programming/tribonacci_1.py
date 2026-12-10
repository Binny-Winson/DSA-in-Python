# Tribonacci with memoization

# time complexity: O(n)
# Space complexity: O(n)

import time

tribonacci_dict = {0: 0, 1: 1, 2: 1}


def tribonacci(n):
    if n in tribonacci_dict:
        return tribonacci_dict[n]

    tribonacci_dict[n] = tribonacci(n - 1) + tribonacci(n - 2) + tribonacci(n - 3)
    return tribonacci_dict[n]


def main():
    start_time = time.perf_counter()
    print(tribonacci(15))
    print(time.perf_counter() - start_time)


main()


# To bring tribonacci_dict inside tribonacci(n) without resetting it on every recursive call, you can either use an
# inner helper function (cleanest and safest) or pass memo as an optional parameter.

"""
def tribonacci(n: int) -> int:
    tribonacci_dict = {0: 0, 1: 1, 2: 1}

    def helper(k: int) -> int:
        if k in tribonacci_dict:
            return tribonacci_dict[k]
        tribonacci_dict[k] = helper(k - 1) + helper(k - 2) + helper(k - 3)
        return tribonacci_dict[k]

    return helper(n)
"""
