# Write a function, palindrome, that takes in a string and returns a boolean indicating whether or not the string is the same forwards and backwards.

# You must solve this recursively.


def palindrome(s):
    if len(s) <= 1:  # Always order the base case first
        return True
    if (
        s[0] != s[-1]
    ):  # Return False immediately if the outer letters don't match, and only recurse if they do:
        return False
    return palindrome(s[1:-1])


# Test cases
print(palindrome("pop"))  # -> True
print(palindrome("kayak"))  # -> True
print(palindrome("pops"))  # -> False
print(palindrome("boot"))  # -> False
print(palindrome("rotator"))  # -> True
print(palindrome("abcbca"))  # -> False
print(palindrome(""))  # -> True
print(palindrome("noon"))  # -> True
