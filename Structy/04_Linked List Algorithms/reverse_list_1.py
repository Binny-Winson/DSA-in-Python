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


# def reverse_list(head):
#     current = head
#     prev = None
#     while current is not None:
#         next_node = current.next
#         current.next = prev
#         prev = current
#         current = next_node
#     return prev


# 2. Two Ways to Write reverse_list Recursively


# Option A: Passing prev as a Default Parameter (Matches Your Exact Logic!)

# This is Structy's preferred recursive solution because it mirrors your exact 3-pointer steps:


def reverse_list(head, prev=None):
    if head is None:
        return prev
    next_node = head.next
    head.next = prev
    return reverse_list(next_node, head)


# Option B: Classic Single-Parameter Recursion (Reversing on the Way Back Up)

# If a problem strictly forbids adding prev=None to the function signature:

"""
def reverse_list(head):
    if head is None or head.next is None:
        return head

    new_head = reverse_list(head.next)  # Reverse everything after head
    head.next.next = head               # Make the next node point back to head
    head.next = None                    # Cut head's old forward pointer
    return new_head

"""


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
