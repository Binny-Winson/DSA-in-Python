# Write a function, get_node_value, that takes in the head of a linked list and an index. The function should return
# the value of the linked list at the specified index.

# If there is no node at the given index, then return None.


class Node:
    def __init__(self, val):
        self.val = val
        self.next = None


a = Node("a")
b = Node("b")
c = Node("c")
d = Node("d")

a.next = b
b.next = c
c.next = d


def get_node_value(head, index):
    if head is None:
        return None
    if (
        index == 0
    ):  # if index is 0 then the value we are looking for is of the head node
        return head.val
    return get_node_value(head.next, index - 1)


# Test cases
print(get_node_value(a, 2))  # 'c'
print(get_node_value(a, 3))  # 'd'
print(get_node_value(a, 7))  # None
