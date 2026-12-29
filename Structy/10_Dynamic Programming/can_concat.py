def can_concat(s, words):
    return _can_concat(s, words, 0, {})


def _can_concat(s, words, i, memo):
    if i in memo:
        return memo[i]

    if i == len(s):
        return True

    for word in words:
        if s.startswith(word, i):
            if _can_concat(s, words, i + len(word), memo) == True:
                memo[i] = True
                return True
    memo[i] = False
    return False


# Test cases
print(can_concat("oneisnone", ["one", "none", "is"]))  #  -> True
print(can_concat("oneisnone", ["on", "e", "is"]))  #  -> False
print(can_concat("oneisnone", ["on", "e", "is", "n"]))  #  -> True
print(can_concat("foodisgood", ["is", "g", "ood", "f"]))  #  -> True
print(can_concat("santahat", ["santah", "hat"]))  #  -> False
print(can_concat("santahat", ["santah", "san", "hat", "tahat"]))  #  -> True
print(
    can_concat(
        "rrrrrrrrrrrrrrrrrrrrrrrrrrx", ["r", "rr", "rrr", "rrrr", "rrrrr", "rrrrrr"]
    )
)  #  -> False
print(can_concat("fooisgood", ["foo", "is", "g", "ood", "f"]))  # -> True
