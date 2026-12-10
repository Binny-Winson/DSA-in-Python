# n = number of nodes
# Time: O(n)
# Space: O(n)


def remove_node(head, target_val):
    if (
        head is None
    ):  # Base Case: If we reach the end of the list without finding the target, return None.
        return None
    if (
        head.val == target_val
    ):  # The Removal Step (Target found): When the current node matches target_val, we skip it by returning head.next (the node right after it) to whatever called this function.
        return head.next

    head.next = remove_node(
        head.next, target_val
    )  # The recursive step of the Re-wiring Step (Stitching back together)
    return head


class Node:
    def __init__(self, val):
        self.val = val
        self.next = None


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


def print_head(head):
    while head is not None:
        print(head.val)
        head = head.next


print_head(remove_node(a, "c"))
# a -> b -> d -> e -> f
