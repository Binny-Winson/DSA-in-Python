def is_palindrome(s):
    i = 0
    j = len(s) - 1

    while i < j:
        if s[i] != s[j]:
            return False
        i += 1
        j -= 1
    return True


# Test cases
print(is_palindrome("pop"))  # -> True
print(is_palindrome("kayak"))  # -> True
print(is_palindrome("pops"))  # -> False
print(is_palindrome("boot"))  # -> False
print(is_palindrome("rotator"))  # -> True
print(is_palindrome("abcbca"))  # -> False
print(is_palindrome(""))  # -> True
