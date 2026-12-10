# Write a function, remove_node, that takes in the head of a linked list and a target value as arguments. The function
# should delete the node containing the target value from the linked list and return the head of the resulting linked
# list. If the target appears multiple times in the linked list, only remove the first instance of the target in the
# list.

# Do this in-place.

# You may assume that the input list is non-empty.

# You may assume that the input list contains the target.


# n = number of nodes
# Time: O(n)
# Space: O(1)


def remove_node(head, target_val):
    dummy = Node(None)
    dummy.next = head
    prev = dummy
    current = head

    while current is not None:
        if current.val == target_val:
            prev.next = current.next
            break
        prev = current
        current = current.next
    dummy.next = None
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
