def uncompress(s):
    uncompressed_text = []
    number = 0

    i = 0
    j = 0

    while j < len(s):
        if s[j].isdigit():
            j += 1
        else:
            number = int(s[i:j])
            uncompressed_text.append(number * s[j])
            j += 1
            i = j
    return "".join(uncompressed_text)


# Test cases
print(uncompress("2c3a1t"))  # -> 'ccaaat'
print(uncompress("4s2b"))  # -> 'ssssbb'
print(uncompress("2p1o5p"))  # -> 'ppoppppp'
print(uncompress("3n12e2z"))  # -> 'nnneeeeeeeeeeeezz'
print(
    uncompress("127y")
)  # -> 'yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy'
