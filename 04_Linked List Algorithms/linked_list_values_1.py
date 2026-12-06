class Node:
    def __init__(self, val):
        self.val = val
        self.next = None


a = Node("A")
b = Node("B")
c = Node("C")
d = Node("D")

a.next = b
b.next = c
c.next = d

values = []


def linked_list_values(head):
    if head is None:
        return
    values.append(head.val)
    linked_list_values(head.next)
    return values


# Test Case 0
print(linked_list_values(a))  # -> [ 'a', 'b', 'c', 'd' ]


# Test Case 1
x = Node("x")
y = Node("y")

x.next = y

# x -> y

print(linked_list_values(x))  # -> [ 'x', 'y' ]


# Test Case 2
q = Node("q")

# q

print(linked_list_values(q))  # -> [ 'q' ]


# Test Case 3
print(linked_list_values(None))  # -> [ ]
