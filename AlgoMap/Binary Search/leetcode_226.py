# Given the root of a binary tree, invert the tree, and return its root.


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

    def __str__(self):
        return str(self.val)


def invert_tree(root):
    if not root:
        return

    stack = [root]

    while stack:
        current = stack.pop()
        current.left, current.right = current.right, current.left

        if current.left:
            stack.append(current.left)
        if current.right:
            stack.append(current.right)
    return root


# --- Example 1: [4, 2, 7, 1, 3, 6, 9] ---
root1 = TreeNode(4)
root1.left = TreeNode(2)
root1.right = TreeNode(7)
root1.left.left = TreeNode(1)
root1.left.right = TreeNode(3)
root1.right.left = TreeNode(6)
root1.right.right = TreeNode(9)

print(invert_tree(root1))


# --- Example 2: [2, 1, 3] ---
root2 = TreeNode(2)
root2.left = TreeNode(1)
root2.right = TreeNode(3)

print(invert_tree(root2))


# --- Example 3: [] ---
root3 = None

print(invert_tree(root3))
