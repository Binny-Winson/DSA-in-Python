def lexical_order(word_1, word_2, alphabet):
    max_len = max(len(word_1), len(word_2))
    for i in range(max_len):
        value_1 = alphabet.find(word_1[i]) if i < len(word_1) else float("-inf")
        value_2 = alphabet.find(word_2[i]) if i < len(word_2) else float("-inf")
        if value_1 < value_2:
            return True
        elif value_2 < value_1:
            return False
    return True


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
