def has_substring_anagram(s, anagram):
    l = len(anagram)
    anagram_set = set(anagram)
    current_set = set(s[:l])
    if current_set == anagram_set:
        return True
    else:
        for i in range(len(s) - l):
            current_set.remove(s[i])
            current_set.add(s[i + l])
            if current_set == anagram_set:
                return True
    return False


print(has_substring_anagram("greyhounds", "hoy"))  # --> True
