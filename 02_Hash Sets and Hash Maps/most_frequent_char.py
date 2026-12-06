# Write a function, most_frequent_char, that takes in a string as an argument. The function should return the most
# frequent character of the string. If there are ties, return the character that appears earlier in the string.

# You can assume that the input string is non-empty.


def most_frequent_char(s):
    most_frequent = {}
    for char in s:
        if char not in most_frequent:
            most_frequent[char] = 0
        most_frequent[char] += 1

    most = None

    for char in s:
        if most is None or most_frequent[char] > most_frequent[most]:
            most = char
    return most


# test_00
print(most_frequent_char("bookeeper"))  # -> 'e'

# test_01
print(
    most_frequent_char("david")
)  # -> 'd' (tie between 'd' at index 0 and 'd' at index 4)

# test_02
print(most_frequent_char("abby"))  # -> 'b'

# test_03
print(
    most_frequent_char("mississippi")
)  # -> 'i' (tie between 'i' and 's' at 4 each; 'i' appears earlier)

# test_04
print(
    most_frequent_char("potato")
)  # -> 'o' (tie between 'o' and 't' at 2 each; 'o' appears earlier)

# test_05
print(most_frequent_char("eleventennine"))  # -> 'e'

# test_06
print(
    most_frequent_char("riverbed")
)  # -> 'r' (tie between 'r' and 'e' at 2 each; 'r' appears earlier)
