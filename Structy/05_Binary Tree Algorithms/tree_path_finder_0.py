def path_finder(root, target):
    if root is None:
        return

    path = []
    stack = [root]

    while stack:
        current = stack.pop()
        path.append(current.val)
        if current.right.val is not None and current.right.val == target:
            path.append(current.right.val)
        elif current.left.val is not None and current.left.val == target:
            path.append(current.left.val)

        if current.left:
            stack.append(current.left)
        if current.right:
            stack.append(current.right)
    return path
