def quickest_concat(s, words):
    result = _quickest_concat(s, words, 0, {})
    if result == float("inf"):
        return -1
    else:
        return result


def _quickest_concat(s, words, i, memo):
    if i in memo:
        return memo[i]

    if i == len(s):
        return 0

    min_words = float("inf")

    for word in words:
        if s.startswith(word, i):
            num_words = 1 + _quickest_concat(s, words, i + len(word), memo)
            min_words = min(min_words, num_words)

    memo[i] = min_words
    return min_words


# Test cases
print(quickest_concat("caution", ["ca", "ion", "caut", "ut"]))  # -> 2
print(quickest_concat("caution", ["ion", "caut", "caution"]))  # -> 1
print(
    quickest_concat("respondorreact", ["re", "or", "spond", "act", "respond"])
)  # -> 4
print(quickest_concat("simchacindy", ["sim", "simcha", "acindy", "ch"]))  # -> 3
print(quickest_concat("simchacindy", ["sim", "simcha", "acindy"]))  # -> -1
print(quickest_concat("uuuuuu", ["u", "uu", "uuu", "uuuu"]))  # -> 2
print(quickest_concat("rongbetty", ["wrong", "bet"]))  # -> -1
print(
    quickest_concat(
        "uuuuuuuuuuuuuuuuuuuuuuuuuuuuuuu", ["u", "uu", "uuu", "uuuu", "uuuuu"]
    )
)  # -> 7
