def lexical_order(word_1, word_2, alphabet):
    min_len = min(len(word_1), len(word_2))
    for i in range(min_len):
        if word_1[i] != word_2[i]:
            return alphabet.find(word_1[i]) < alphabet.find(word_2[i])

    # If one word is a prefix of the other (or they are identical),
    # the shorter (or equal) word comes first
    # If two words are the same then the below line returns True

    return len(word_1) <= len(word_2)


# Test cases
alphabet = "abcdefghijklmnopqrstuvwxyz"
print(lexical_order("apple", "dock", alphabet))  # -> True

alphabet = "abcdefghijklmnopqrstuvwxyz"
print(lexical_order("apple", "ample", alphabet))  # -> False

alphabet = "abcdefghijklmnopqrstuvwxyz"
print(lexical_order("app", "application", alphabet))  # -> True

alphabet = "abcdefghijklmnopqrstuvwxyz"
print(lexical_order("backs", "backdoor", alphabet))  # -> False

alphabet = "ghzstijbacdopnfklmeqrxyuvw"
print(lexical_order("zoo", "dinner", alphabet))  # -> True

alphabet = "ghzstijbacdopnfklmeqrxyuvw"
print(lexical_order("leaper", "leap", alphabet))  # -> False

alphabet = "ghzstijbacdopnfklmeqrxyuvw"
print(lexical_order("backs", "backdoor", alphabet))  # -> True

alphabet = "ghzstijbacdopnfklmeqrxyuvw"
print(lexical_order("semper", "semper", alphabet))  # -> True
