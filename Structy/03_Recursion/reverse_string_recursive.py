# Write a function, reverse_string, that takes in a string as an argument. The function should return the string with
# its characters in reverse order. You must do this recursively.


def reverse_string(string):
    if len(string) == 0:
        return ""
    return string[-1] + reverse_string(string[:-1])


# Test cases
print(reverse_string("hello"))  # -> "olleh"
print(reverse_string("abcdefg"))  # -> "gfedcba"
print(reverse_string("stopwatch"))  # -> "hctawpots"
print(reverse_string(""))  # -> ""
