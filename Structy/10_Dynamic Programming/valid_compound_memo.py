def valid_compound(compound, elements):
    return _valid_compound(compound, elements, 0, {})


def _valid_compound(compound, elements, i, memo):
    if i in memo:
        return memo[i]

    if i == len(compound):
        return True

    for element in elements:
        if compound.startswith(element.lower(), i):
            if _valid_compound(compound, elements, i + len(element), memo) == True:
                memo[i] = True
                return True
    memo[i] = False
    return False


# Test cases
print(
    valid_compound(
        "neco",
        [
            "Ne",
            "O",
            "Be",
            "I",
            "N",
            "Os",
            "Si",
            "S",
            "Co",
            "C",
            "Ir",
        ],
    )
)  # -> True


print(
    valid_compound(
        "nerco",
        [
            "Ne",
            "O",
            "Be",
            "I",
            "N",
            "Os",
            "Si",
            "S",
            "Co",
            "C",
            "Ir",
        ],
    )
)  # -> False


print(
    valid_compound(
        "sir",
        [
            "Ne",
            "O",
            "Be",
            "I",
            "N",
            "Os",
            "Si",
            "S",
            "Co",
            "C",
            "Ir",
        ],
    )
)  # -> True


print(
    valid_compound(
        "noses",
        [
            "Ne",
            "O",
            "Be",
            "I",
            "N",
            "Os",
            "Si",
            "S",
            "Co",
            "C",
            "Ir",
        ],
    )
)  # -> False


print(
    valid_compound(
        "onbeinos",
        [
            "Ne",
            "O",
            "Be",
            "I",
            "N",
            "Os",
            "Si",
            "S",
            "Co",
            "C",
            "Ir",
        ],
    )
)  # -> True


print(
    valid_compound(
        "cocococococococococococococococococococococococococococococox",
        [
            "Ne",
            "O",
            "Be",
            "I",
            "N",
            "Os",
            "Si",
            "S",
            "Co",
            "C",
            "Ir",
        ],
    )
)  # -> False
