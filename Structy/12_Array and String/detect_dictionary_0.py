# Write a function, detectDictionary, that takes in a dictionary of words and an alphabet string. The function should
# return a boolean indicating whether or not all words of the dictionary are lexically-ordered according to the alphabet.

# You can assume that all characters are lowercase a-z.

# You can assume that the alphabet contains all 26 letters.

# n = # of words in dictionary
# k = # length of longest word
# Time: O(nk)
# Space: O(1)


def detect_dictionary(dictionary, alphabet):
    # Step 1: Loop through adjacent pairs of words, stopping at the second-to-last word
    l = 0
    while l < len(dictionary) - 1:
        # Grab two adjacent words (word_1, word_2) and find the shorter length.
        word_1 = dictionary[l]
        word_2 = dictionary[l + 1]
        min_len = min(len(word_1), len(word_2))
        #     Loop through each character up to the shorter length:
        #    - If characters differ:
        #        - If word_1's char comes after word_2's char in alphabet -> RETURN False.
        #        - Otherwise, stop checking this pair (BREAK).
        for i in range(min_len):
            if word_1[i] != word_2[i]:
                if alphabet.find(word_1[i]) > alphabet.find(word_2[i]):
                    return False
                break
        #     If all compared characters matched (prefix case like "apple" vs "app"):
        #    - If word_1 is longer than word_2 -> RETURN False.
        else:
            if len(word_1) > len(word_2):
                return False
        # Move to the next pair of words.
        l += 1
    # If all pairs pass, RETURN True.
    return True


# Test cases
dictionary = ["zoo", "tick", "tack", "door"]
alphabet = "ghzstijbacdopnfklmeqrxyuvw"
print(detect_dictionary(dictionary, alphabet))  # -> True


dictionary = ["zoo", "tack", "tick", "door"]
alphabet = "ghzstijbacdopnfklmeqrxyuvw"
print(detect_dictionary(dictionary, alphabet))  # -> False


dictionary = ["zoos", "zoo", "tick", "tack", "door"]
alphabet = "ghzstijbacdopnfklmeqrxyuvw"
print(detect_dictionary(dictionary, alphabet))  # -> False


dictionary = ["miles", "milestone", "proper", "process", "goal"]
alphabet = "mnoijpqrshkltabcdefguvwzxy"
print(detect_dictionary(dictionary, alphabet))  # -> True


dictionary = ["miles", "milestone", "pint", "proper", "process", "goal"]
alphabet = "mnoijpqrshkltabcdefguvwzxy"
print(detect_dictionary(dictionary, alphabet))  # -> True


dictionary = ["miles", "milestone", "pint", "proper", "process", "goal", "apple"]
alphabet = "mnoijpqrshkltabcdefguvwzxy"
print(detect_dictionary(dictionary, alphabet))  # -> False
