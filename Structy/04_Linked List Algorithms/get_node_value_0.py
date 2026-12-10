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
    current = head
    ind = 0
    while current is not None:
        if ind == index:
            return current.val
        ind += 1
        current = current.next
    return None


print(get_node_value(a, 2))  # 'c'
print(get_node_value(a, 3))  # 'd'
print(get_node_value(a, 7))  # None
