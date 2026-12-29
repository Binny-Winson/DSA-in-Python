class MinHeap:
    def __init__(self, items=None):
        self.list = list(items) if items is not None else []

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
        self.sift_up(self.size() - 1)

    def sift_down(self, index):
        current_index = index
        while current_index < self.size() - 1:
            left_child_index = (2 * current_index) + 1
            right_child_index = (2 * current_index) + 2

            left_child_val = (
                float("inf")
                if left_child_index >= self.size()
                else self.list[left_child_index]
            )
            right_child_val = (
                float("inf")
                if right_child_index >= self.size()
                else self.list[right_child_index]
            )

            smaller_child_value = min(left_child_val, right_child_val)
            smaller_child_index = (
                left_child_index
                if left_child_val < right_child_val
                else right_child_index
            )

            if self.list[current_index] > smaller_child_value:
                self.swap(current_index, smaller_child_index)
                current_index = smaller_child_index
            else:
                break

    def extract_min(self):
        if self.is_empty():
            return None
        if self.size() == 1:
            return self.list.pop()

        min_val = self.list[0]
        self.list[0] = self.list.pop()
        self.sift_down(0)
        return min_val


def kth_largest(numbers, k):
    heap = MinHeap()
    for num in numbers:
        heap.insert(num)
        if heap.size() > k:
            heap.extract_min()
    return heap.extract_min()


# Test cases
print(kth_largest([9, 2, 6, 6, 1, 5, 8, 7], 3))  # -> 7
print(kth_largest([9, 2, 6, 6, 1, 5, 8, 7], 4))  # -> 6
print(kth_largest([9, 2, 6, 6, 1, 5, 8, 7], 5))  # -> 6
print(kth_largest([10, 1, 8, 5, 2, 4], 2))  # -> 8
print(kth_largest([4, 3, 1, 2], 1))  # -> 4
print(kth_largest([4, 3, 1, 2], 4))  # -> 1
print(kth_largest([100], 1))  # -> 100
