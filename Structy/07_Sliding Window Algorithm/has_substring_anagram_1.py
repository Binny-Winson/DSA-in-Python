# Note: using set instead of a frequency dictionary will still crash or give wrong answers whenever a substring has
# duplicate characters. Below is a better solution using hash map (Python dictionary) function called Counter from the
# collections library.

from collections import Counter


def has_substring_anagram(s, anagram):
    l = len(anagram)
    anagram_count = Counter(anagram)
    current_count = Counter(s[:l])

    if current_count == anagram_count:
        return True
    else:
        for i in range(len(s) - l):
            current_count[s[i]] -= 1
            if current_count[s[i]] == 0:
                del current_count[s[i]]
            current_count[s[i + l]] += 1

            if current_count == anagram_count:
                return True
    return False


# test_00
print(has_substring_anagram("greyhounds", "hoy"))  # -> True ("yho")

# test_01
print(has_substring_anagram("gruyheonds", "hoy"))  # -> False

# test_02
print(has_substring_anagram("breakdowns", "snow"))  # -> True ("owns")

# test_03
print(has_substring_anagram("dermatoglyphics", "red"))  # -> True ("der")

# test_04
print(has_substring_anagram("southernly", "thorny"))  # -> False

# test_05
print(has_substring_anagram("southernly", "nerlysouth"))  # -> True ("southernly")
