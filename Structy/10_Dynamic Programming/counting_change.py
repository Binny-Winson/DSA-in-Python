def counting_change(amount, coins):
    return _counting_change(amount, coins, 0, {})


def _counting_change(amount, coins, i, memo):
    key = (amount, i)

    if key in memo:
        return memo[key]

    if amount == 0:
        return 1

    if i == len(coins):
        return 0

    coin = coins[i]

    total_ways = 0

    for qty in range(0, (amount // coin) + 1):
        remainder = amount - (qty * coin)
        total_ways += _counting_change(remainder, coins, i + 1, memo)

    memo[key] = total_ways
    return total_ways


# Test cases
print(counting_change(512, [1, 5, 10, 25]))  # -> 20119
print(counting_change(1000, [1, 5, 10, 25]))  # -> 142511
print(counting_change(240, [1, 2, 3, 4, 5, 6, 7, 8, 9]))  # -> 1525987916
