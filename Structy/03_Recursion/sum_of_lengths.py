# Write a function sumOfLengths that takes in a list of strings and returns the total length of the strings.

# You must solve this recursively.


def sum_of_lengths(strings):
    if len(strings) == 0:
        return 0
    return len(strings[-1]) + sum_of_lengths(strings[:-1])


# Test cases
print(sum_of_lengths(["goat", "cat", "purple"]))  # -> 13
print(sum_of_lengths(["bike", "at", "pencils", "phone"]))  # -> 18
print(sum_of_lengths([]))  # -> 0
print(sum_of_lengths(["", " ", "  ", "   ", "    ", "     "]))  # -> 15
print(sum_of_lengths(["0", "313", "1234567890"]))  # -> 14
