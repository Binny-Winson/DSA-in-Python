def most_frequent_char(s):
    most_frequent = {}
    for char in s:
        if char in most_frequent:
            most_frequent[char] += 1
        else:
            most_frequent[char] = 1
    return max(most_frequent.values())


print(most_frequent_char('bookeeper'))
