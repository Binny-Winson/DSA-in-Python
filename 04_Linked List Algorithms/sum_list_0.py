class Node:
    def __init__(self, val):
        self.val = val
        self.next = None


def sum_list(head):
    current = head
    sum = 0
    while current is not None:
        sum += current.val
        current = current.next
    return sum


# test_00
a = Node(2)
b = Node(8)
c = Node(3)
d = Node(-1)
e = Node(7)

a.next = b
b.next = c
c.next = d
d.next = e

# 2 -> 8 -> 3 -> -1 -> 7

print(sum_list(a))  # 19


# test_01
x = Node(38)
y = Node(4)

x.next = y

# 38 -> 4

print(sum_list(x))  # 42


# test_02
z = Node(100)

# 100

print(sum_list(z))  # 100


# test_03
print(sum_list(None))  # 0
