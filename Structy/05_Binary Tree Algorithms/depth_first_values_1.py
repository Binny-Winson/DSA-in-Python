# Write a function, depth_first_values, that takes in the root of a binary tree. The function should return a list
# containing all values of the tree in depth-first order.


# n = number of nodes
# Time: O(n^2)
# Space: O(n)


class Node:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def depth_first_values(root):
    if not root:
        return []

    left_values = depth_first_values(root.left)
    right_values = depth_first_values(root.right)

    return [root.val, *left_values, *right_values]


# Test cases
a = Node("a")
b = Node("b")
c = Node("c")
d = Node("d")
e = Node("e")
f = Node("f")
a.left = b
a.right = c
b.left = d
b.right = e
c.right = f

#      a
#    /   \
#   b     c
#  / \     \
# d   e     f

print(depth_first_values(a))
#   -> ['a', 'b', 'd', 'e', 'c', 'f']


a = Node("a")
b = Node("b")
c = Node("c")
d = Node("d")
e = Node("e")
f = Node("f")
g = Node("g")
a.left = b
a.right = c
b.left = d
b.right = e
c.right = f
e.left = g

#      a
#    /   \
#   b     c
#  / \     \
# d   e     f
#    /
#   g

print(depth_first_values(a))
#   -> ['a', 'b', 'd', 'e', 'g', 'c', 'f']


a = Node("a")
#     a
print(depth_first_values(a))
#   -> ['a']


a = Node("a")
b = Node("b")
c = Node("c")
d = Node("d")
e = Node("e")
a.right = b
b.left = c
c.right = d
d.right = e
#      a
#       \
#        b
#       /
#      c
#       \
#        d
#         \
#          e

print(depth_first_values(a))
#   -> ['a', 'b', 'c', 'd', 'e']


print(depth_first_values(None))
#   -> []
