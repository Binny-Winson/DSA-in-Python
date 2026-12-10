memo = {0: 0, 1: 1, 2: 1}


def _trib(n):
    if n in memo:
        return memo[n]
    memo[n] = _trib(n - 3) + _trib(n - 2) + _trib(n - 1)
    return memo[n]


print(_trib(15))
print(memo)
