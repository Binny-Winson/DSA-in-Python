from collections import deque


def combine_intervals(intervals):
    sorted_intervals = deque(sorted(intervals, key=lambda x: x[0]))

    combined_intervals = [sorted_intervals.popleft()]

    while sorted_intervals:
        last_start, last_end = combined_intervals[-1]
        cur_start, cur_end = sorted_intervals.popleft()

        if cur_start <= last_end:
            combined_intervals[-1] = (last_start, max(last_end, cur_end))
        else:
            combined_intervals.append((cur_start, cur_end))
    return combined_intervals


# Test cases
intervals = [
    (1, 4),
    (12, 15),
    (3, 7),
    (8, 13),
]

print(combine_intervals(intervals))
# -> [ (1, 7), (8, 15) ]

intervals = [
    (6, 8),
    (2, 9),
    (10, 12),
    (20, 24),
]
print(combine_intervals(intervals))
# -> [ (2, 9), (10, 12), (20, 24) ]


intervals = [
    (3, 7),
    (5, 8),
    (1, 5),
]
print(combine_intervals(intervals))
# -> [ (1, 8) ]


intervals = [
    (3, 7),
    (10, 13),
    (5, 8),
    (27, 31),
    (1, 5),
    (12, 16),
    (20, 22),
]
print(combine_intervals(intervals))
# -> [ (1, 8), (10, 16), (20, 22), (27, 31) ]


intervals = [
    (3, 7),
    (10, 13),
    (5, 8),
    (27, 31),
    (1, 5),
    (12, 16),
    (20, 32),
]
print(combine_intervals(intervals))
# -> [ (1, 8), (10, 16), (20, 32) ]


intervals = [
    (64, 70),
    (50, 55),
    (62, 65),
    (12, 50),
    (72, 300000),
]
print(combine_intervals(intervals))
# -> [ (12, 55), (62, 70), (72, 300000) ]
