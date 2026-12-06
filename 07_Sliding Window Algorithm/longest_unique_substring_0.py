def longest_unique_substring(s):
    longest = 0
    start = 0
    seen = set()

    for end in range(len(s)):
        while s[end] in seen:
            seen.remove(s[start])
            start += 1
        seen.add(s[end])
        longest = max(end - start + 1, longest)
    return longest


print(longest_unique_substring("abcabcqbb"))  # -> 4 ("abcq" or "bcqa")
print(longest_unique_substring("bbbbb"))  # -> 1 ("b")
print(longest_unique_substring("pwwkew"))  # -> 3 ("wke")
print(longest_unique_substring(""))  # -> 0
