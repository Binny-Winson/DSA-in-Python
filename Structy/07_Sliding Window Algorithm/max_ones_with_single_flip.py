def max_ones_with_single_flip(s):
    start = 0
    max_ones = 0
    zero_count = 0

    for end in range(len(s)):
        if s[end] == "0":
            zero_count += 1
        while zero_count > 1:
            if s[start] == "0":
                zero_count -= 1
            start += 1
        max_ones = max(end - start + 1, max_ones)
    return max_ones


# Test cases
print(max_ones_with_single_flip("10110110"))  # -> 5
print(max_ones_with_single_flip("011101101111"))  # -> 7
print(max_ones_with_single_flip("111"))  # -> 3
print(max_ones_with_single_flip("01101"))  # -> 4
print(max_ones_with_single_flip("10110111011110111011111"))  # -> 9
