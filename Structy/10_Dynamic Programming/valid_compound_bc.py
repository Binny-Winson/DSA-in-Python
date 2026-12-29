def valid_compound(compound, elements):
    if compound == "":
        return True

    for element in elements:
        if compound.startswith(element.lower()):
            subcompound = compound[len(element) :]
            if valid_compound(subcompound, elements) == True:
                return True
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
