from collections import deque


def combine_intervals(intervals):
    if not intervals:
        return []
    sorted_intervals = deque(sorted(intervals, key=lambda x: x[0]))

    combined_intervals = [sorted_intervals.popleft()]  #  Be sure to create a list

    while sorted_intervals:
        curr_start, curr_end = (
            sorted_intervals.popleft()
        )  # 4. if you don't remove sorted_intervals[0] with .popleft(), the loop keeps checking the exact same item forever.
        last_start, last_end = combined_intervals[
            -1
        ]  #  As combined_intervals grows, you must compare the incoming interval against the most recently added interval (combined_intervals[-1]), not combined_intervals[0]

        if (
            curr_start <= last_end
        ):  #  Use <= so touching intervals like (1, 4) and (4, 7) merge into (1, 7).
            combined_intervals[-1] = (
                last_start,
                max(last_end, curr_end),
            )  #  tuples are immutable, so we are replacing the entire tuple instead. Use max() so an inner interval like (2, 3) inside (1, 10) doesn't shrink the end time down to 3.
        else:
            combined_intervals.append(
                (curr_start, curr_end)
            )  #  be sure to append a tuple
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
