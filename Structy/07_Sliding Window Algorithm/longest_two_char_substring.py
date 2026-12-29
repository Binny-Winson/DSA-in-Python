from collections import Counter


def longest_two_char_substring(s):
    longest = 0
    start = 0
    window_counter = Counter()

    for end, leading_char in enumerate(s):
        window_counter[leading_char] += 1
        while len(window_counter) > 2:
            trailing_char = s[start]
            window_counter[trailing_char] -= 1
            if window_counter[trailing_char] == 0:
                del window_counter[trailing_char]
            start += 1
        if len(window_counter) == 2:
            longest = max(end - start + 1, longest)
    return longest


# Test cases
print(longest_two_char_substring("xyzyyx"))  # -> 4 ('yzyy')
print(longest_two_char_substring("qrss"))  # -> 3
print(longest_two_char_substring("ababba"))  # -> 6
print(longest_two_char_substring("ttttttt"))  # -> 0
print(longest_two_char_substring("abacbbcbxadd"))  # -> 5
