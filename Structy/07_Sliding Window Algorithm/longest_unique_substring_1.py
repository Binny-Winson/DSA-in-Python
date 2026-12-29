# longest unique substring --> solved using hash map (dict)
# Write a function that takes in a string as an argument. The function should return the length of the longest
# substring that consists of only unique characters.

from collections import Counter


def longest_unique_substring(s):
    lus = Counter()
    longest = 0
    start = 0

    for end in range(len(s)):
        lus[s[end]] += 1
        while lus[s[end]] > 1:
            lus[s[start]] -= 1
            start += 1
        longest = max(end - start + 1, longest)
    return longest


# Standard repeating patterns
print(longest_unique_substring("abcabcbb"))  # -> 3 ("abc")
print(longest_unique_substring("pwwkew"))  # -> 3 ("wke")
print(longest_unique_substring("abcbda"))  # -> 4 ("cbda")

# All identical characters
print(longest_unique_substring("bbbbb"))  # -> 1 ("b")

# All unique characters (entire string is the answer)
print(longest_unique_substring("abcdef"))  # -> 6 ("abcdef")

# Edge cases: empty & single-character strings
print(longest_unique_substring("a"))  # -> 1 ("a")
print(longest_unique_substring(""))  # -> 0 ("")
