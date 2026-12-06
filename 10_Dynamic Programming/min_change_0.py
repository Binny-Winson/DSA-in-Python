def min_change(amount, coins):
    if amount < 0:
        return float("inf")
    if amount == 0:
        return 0

    min_coins = float("inf")
    for coin in coins:
        num_coins = 1 + min_change(amount - coin, coins)
        min_coins = min(min_coins, num_coins)

    return min_coins


print(min_change(8, [1, 5, 4, 12]))
print(min_change(13, [1, 9, 5, 14, 30]))
