def house_robber(nums):
    prev_2, prev_1 = 0, 0

    for num in nums:
        current = max(prev_2 + num, prev_1)
        prev_2 = prev_1
        prev_1 = current

    return prev_1


# Test cases
nums = [
    72,
    62,
    10,
    6,
    20,
    19,
    42,
    46,
    24,
    78,
    30,
    41,
    75,
    38,
    23,
    28,
    66,
    55,
    12,
    17,
    9,
    12,
    3,
    1,
    19,
    30,
    50,
    20,
]
print(house_robber(nums))  # -> 488
