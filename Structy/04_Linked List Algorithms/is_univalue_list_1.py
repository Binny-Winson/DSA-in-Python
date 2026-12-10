# n = number of nodes
# Time: O(n)
# Space: O(n)


def is_univalue_list(head, prev_val=None):
    if head is None:
        return True
    if prev_val is not None and head.val != prev_val:
        return False
    return is_univalue_list(head.next, head.val)


# Test cases
class Node:
    def __init__(self, val):
        self.val = val
        self.next = None


a = Node(7)
b = Node(7)
c = Node(7)

a.next = b
b.next = c

# 7 -> 7 -> 7

print(is_univalue_list(a))  # True


a = Node(7)
b = Node(7)
c = Node(4)

a.next = b
b.next = c

# 7 -> 7 -> 4

print(is_univalue_list(a))  # False


u = Node(2)
v = Node(2)
w = Node(2)
x = Node(2)
y = Node(2)

u.next = v
v.next = w
w.next = x
x.next = y

# 2 -> 2 -> 2 -> 2 -> 2

print(is_univalue_list(u))  # True


u = Node(2)
v = Node(2)
w = Node(3)
x = Node(3)
y = Node(2)

u.next = v
v.next = w
w.next = x
x.next = y

# 2 -> 2 -> 3 -> 3 -> 2

print(is_univalue_list(u))  # False


z = Node("z")

# z

print(is_univalue_list(z))  # True


u = Node(2)
v = Node(1)
w = Node(2)
x = Node(2)
y = Node(2)

u.next = v
v.next = w
w.next = x
x.next = y

# 2 -> 1 -> 2 -> 2 -> 2

print(is_univalue_list(u))  # False
