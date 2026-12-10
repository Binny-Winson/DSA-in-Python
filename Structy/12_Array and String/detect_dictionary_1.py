def detect_dictionary(dictionary, alphabet):
    for i in range(len(dictionary) - 1):
        current = dictionary[i]
        next = dictionary[i + 1]

        if not lexical_order(current, next, alphabet):
            return False
    return True

def lexical_order(word_1, word_2, alphabet):
    max_len = max(len(word_1), len(word_2))
    for i in range(max_len):
        value_1 = alphabet.find(word_1[i]) if i < len(word_1) else float('-inf')
        value_2 = alphabet.find(word_2[i]) if i < len(word_2) else float('-inf')
        if value_1 < value_2:
            return True
        elif value_2 < value_1:
            return False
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
