# Write a function, anagrams, that takes in two strings as arguments. The function should return a boolean indicating
# whether or not the strings are anagrams. Anagrams are strings that contain the same characters, but in any order.


# def anagrams(s1, s2):
#     return word_count(s1) == word_count(s2)


# def word_count(word):
#     word_count_dict = {}
#     for char in word:
#         if char not in word_count_dict:
#             word_count_dict[char] = 0  #  initializes most_frequent[char] = 0
#         word_count_dict[char] += 1  #  and then immediately runs most_frequent[char] += 1
#     return word_count_dict


def anagrams(s1, s2):
    return word_count(s1) == word_count(s2)


def word_count(word):
    word_count_dict = {}
    for char in word:
        if char in word_count_dict:
            word_count_dict[char] += 1
        else:
            word_count_dict[char] = 1
    return word_count_dict


# test_00
print(anagrams("restful", "fluster"))  # -> True

# test_01
print(anagrams("cats", "tocs"))  # -> False

# test_02
print(anagrams("monkeyswrite", "newyorktimes"))  # -> True

# test_03
print(anagrams("paper", "reapa"))  # -> False

# test_04
print(anagrams("elbow", "below"))  # -> True

# test_05
print(anagrams("tax", "taxi"))  # -> False

# test_06
print(anagrams("taxi", "tax"))  # -> False

# test_07
print(anagrams("night", "thing"))  # -> True

# test_08
print(anagrams("abbc", "aabc"))  # -> False

# test_09 (tests non-anagram words of the same length)
print(anagrams("po", "popp"))  # -> False

# test_10
print(anagrams("pp", "oo"))  # -> false
