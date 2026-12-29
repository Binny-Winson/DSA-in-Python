def quickest_concat(s, words):
    if s == "":
        return 0

    min_words = float("inf")

    for word in words:
        if s.startswith(word):
            suffix = s[len(word) :]
            num_words = 1 + quickest_concat(suffix, words)
            min_words = min(min_words, num_words)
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
