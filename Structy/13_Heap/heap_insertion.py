class MinHeap:
    def __init__(self, items=None):
        self.list = (
            list(items) if items is not None else []
        )  # self.heap = list(items) if items else [] works cleanly here—and you can even shorten it to self.heap = list(items or [])

    def __str__(self):
        return str(self.list)

    def is_empty(self):
        return len(self.list) == 0

    def size(self):
        return len(self.list)

    def swap(self, index_1, index_2):
        self.list[index_1], self.list[index_2] = self.list[index_2], self.list[index_1]

    def sift_up(self, index):
        current_index = index
        while current_index > 0:
            parent_index = (current_index - 1) // 2
            if self.list[current_index] < self.list[parent_index]:
                self.swap(current_index, parent_index)
                current_index = parent_index
            else:
                break

    def insert(self, val):
        self.list.append(val)
        self.sift_up(len(self.list) - 1)


# Test cases

# heap = MinHeap()
# heap.insert(12)
# heap.insert(13)
# heap.insert(11)
# heap.insert(4)
# heap.insert(20)
# heap.insert(9)
# heap.insert(22)
# heap.insert(14)

#
#               4
#            /    \
#          11      9
#         / \    /  \
#       13  20  12  22
#      /
#    14
#
# [ 4, 11, 9, 13, 20, 12, 22, 14 ]

heap = MinHeap()
heap.insert(12)
heap.insert(93)
heap.insert(63)
heap.insert(16)
heap.insert(-500)
heap.insert(21)
heap.insert(11)
heap.insert(43)
heap.insert(-6)
heap.insert(35)
heap.insert(15)
heap.insert(37)
heap.insert(29)
heap.insert(-501)
heap.insert(80)

#                              -501
#                      /                \
#                    -6                -500
#                 /     \            /       \
#               12      15          29        11
#             /  \     /  \       /  \       /  \
#            93  43   35  16    63   37     21  80
#
#
# [ -501, -6, -500, 12, 15, 29, 11, 93, 43, 35, 16, 63, 37, 21, 80 ]


print(heap)
