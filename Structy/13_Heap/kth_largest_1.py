import heapq


def kth_largest(numbers, k):
    heap = []
    for num in numbers:
        heapq.heappush(heap, num)
        if len(heap) > k:
            heapq.heappop(heap)
    return heapq.heappop(heap)


# Test cases
print(kth_largest([9, 2, 6, 6, 1, 5, 8, 7], 3))  # -> 7
print(kth_largest([9, 2, 6, 6, 1, 5, 8, 7], 4))  # -> 6
print(kth_largest([9, 2, 6, 6, 1, 5, 8, 7], 5))  # -> 6
print(kth_largest([10, 1, 8, 5, 2, 4], 2))  # -> 8
print(
    kth_largest(
        [
            4,
            5,
            85,
            77,
            47,
            80,
            37,
            42,
            3,
            6,
            62,
            33,
            69,
            68,
            16,
            20,
            83,
            39,
            14,
            58,
            75,
            35,
            72,
            36,
            19,
            18,
            66,
            61,
            41,
            79,
            28,
            43,
            7,
            24,
            40,
            53,
            32,
            12,
        ],
        9,
    )
)  # -> 68
print(
    kth_largest(
        [
            4,
            5,
            85,
            77,
            47,
            80,
            37,
            42,
            3,
            6,
            62,
            33,
            69,
            68,
            16,
            20,
            83,
            39,
            14,
            58,
            75,
            35,
            72,
            36,
            19,
            18,
            66,
            61,
            41,
            79,
            28,
            43,
            7,
            24,
            40,
            53,
            32,
            12,
        ],
        5,
    )
)  # -> 77
