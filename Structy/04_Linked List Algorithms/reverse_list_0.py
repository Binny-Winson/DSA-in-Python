class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

    def __str__(self):
        values = []
        current = self
        while current is not None:
            values.append(str(current.val))
            current = current.next
        return " -> ".join(values)


def reverse_list(head):
    current = head
    prev = None

    while current is not None:
        next_node = current.next
        current.next = prev
        prev = current
        current = next_node
    return prev


# test: 01
a = Node("a")
b = Node("b")
c = Node("c")
d = Node("d")
e = Node("e")
f = Node("f")

a.next = b
b.next = c
c.next = d
d.next = e
e.next = f

# a -> b -> c -> d -> e -> f

print(reverse_list(a))  # f -> e -> d -> c -> b -> a


# Test: 02
x = Node("x")
y = Node("y")

x.next = y

# x -> y

print(reverse_list(x))  # y -> x


# Test: 03
p = Node("p")

# p

print(reverse_list(p))  # p
