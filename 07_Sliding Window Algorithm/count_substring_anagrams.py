from collections import Counter


def count_substring_anagrams(s, anagram):
    l = len(anagram)
    anagram_count = Counter(anagram)
    current_count = Counter(s[:l])
    count = 0

    if anagram_count == current_count:
        count += 1

    for i in range(len(s) - l):
        current_count[s[i]] -= 1
        if current_count[s[i]] == 0:
            del current_count[s[i]]
        current_count[s[i + l]] += 1
        if current_count == anagram_count:
            count += 1
    return count


# test_00
print(count_substring_anagrams("tacoctacabcatt", "cat"))  # -> 4 ("tac", "cta", "tac", "cat")

# test_01
print(count_substring_anagrams("qtqt", "qt"))              # -> 3 ("qt", "tq", "qt")

# test_02
print(count_substring_anagrams("gattactat", "att"))        # -> 3

# test_03
print(count_substring_anagrams("gattactat", "tag"))        # -> 1

# test_04
print(count_substring_anagrams("rreeadreaerrand", "reade")) # -> 4

# test_05
print(count_substring_anagrams("versorevairlg", "serve"))  # -> 0