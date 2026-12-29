class Node:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next

    def __str__(self):
        values = []
        current = self
        while current is not None:
            values.append(str(current.val))
            current = current.next
        return " -> ".join(values)


def zipper_lists(head_1, head_2):
    if head_1 is None:
        return head_2
    if head_2 is None:
        return head_1

    curr_1 = head_1
    curr_2 = head_2

    while curr_1 is not None and curr_2 is not None:
        next_1 = curr_1.next
        next_2 = curr_2.next

        curr_1.next = curr_2
        if next_1 is None:
            break
        curr_2.next = next_1

        curr_1 = next_1
        curr_2 = next_2
    return head_1


# test_00
a = Node("a")
b = Node("b")
c = Node("c")
a.next = b
b.next = c
# a -> b -> c

x = Node("x")
y = Node("y")
z = Node("z")
x.next = y
y.next = z
# x -> y -> z

print(zipper_lists(a, x))
# -> a -> x -> b -> y -> c -> z

# test_01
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

x = Node("x")
y = Node("y")
z = Node("z")
x.next = y
y.next = z
# x -> y -> z

print(zipper_lists(a, x))
# -> a -> x -> b -> y -> c -> z -> d -> e -> f

# test_02
s = Node("s")
t = Node("t")
s.next = t
# s -> t

one = Node(1)
two = Node(2)
three = Node(3)
four = Node(4)
one.next = two
two.next = three
three.next = four
# 1 -> 2 -> 3 -> 4

print(zipper_lists(s, one))
# -> s -> 1 -> t -> 2 -> 3 -> 4

# test_03
w = Node("w")
# w

one = Node(1)
two = Node(2)
three = Node(3)
one.next = two
two.next = three
# 1 -> 2 -> 3

print(zipper_lists(w, one))
# -> w -> 1 -> 2 -> 3

# test_04
one = Node(1)
two = Node(2)
three = Node(3)
one.next = two
two.next = three
# 1 -> 2 -> 3

w = Node("w")
# w

print(zipper_lists(one, w))
# -> 1 -> w -> 2 -> 3
