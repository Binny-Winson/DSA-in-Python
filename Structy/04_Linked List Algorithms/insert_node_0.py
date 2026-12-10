class Node:
    def __init__(self, val):
        self.val = val
        self.next = None


def insert_node(head, value, index):
    new_node = Node(value)
    count = 0
    while head is not None:
        if count == index:
            new_node.next = head
            head.next = new_node
        count += 1
        head = head.next
    return head


a = Node("a")
b = Node("b")
c = Node("c")
d = Node("d")

a.next = b
b.next = c
c.next = d

# a -> b -> c -> d

insert_node(a, "x", 2)
# a -> b -> x -> c -> d
