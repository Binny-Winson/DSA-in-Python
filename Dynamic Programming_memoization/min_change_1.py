def min_change(amount, coins):
    ans = _min_change(amount, coins, {})
    if ans == float("inf"):
        return -1
    else:
        return ans


def _min_change(amount, coins, memo):
    if amount in memo:
        return memo[amount]
    if amount < 0:
        return float("inf")
    if amount == 0:
        return 0

    min_coins = float("inf")

    for coin in coins:
        new_coins = 1 + _min_change(amount - coin, coins, memo)
        min_coins = min(new_coins, min_coins)
        memo[amount] = min_coins
    return memo[amount]


print(min_change(8, [1, 5, 4, 12]))
print(min_change(13, [1, 9, 5, 14, 30]))
print(min_change(23, [2, 5, 7]))
print(min_change(102, [1, 5, 10, 25]))
print(min_change(200, [1, 5, 10, 25]))
print(min_change(2017, [4, 2, 10]))
print(min_change(271, [10, 8, 265, 24]))
print(min_change(0, [4, 2, 10]))
print(min_change(0, []))
