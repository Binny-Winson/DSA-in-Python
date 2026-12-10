# Write a function, zipper_lists, that takes in the head of two linked lists as arguments. The function should zipper
# the two lists together into single linked list by alternating nodes. If one of the linked lists is longer than the
# other, the resulting list should terminate with the remaining nodes. The function should return the head of the
# zippered linked list.

# Do this in-place, by mutating the original Nodes.

# You may assume that both input lists are non-empty.


# n = length of list 1
# m = length of list 2
# Time: O(min(n, m))
# Space: O(1)


def zipper_lists(head_1, head_2):
    if (
        head_1 is None
    ):  #  If the first list is empty, there is nothing to weave, so return the second list as-is.
        return head_2
    if head_2 is None:  #  If the second list is empty, return the first list as-is.
        return head_1

    curr_1 = head_1
    curr_2 = head_2

    while curr_1 is not None and curr_2 is not None:
        next_1 = curr_1.next  #  Before we change where curr_1.next points, save the rest of list 1 in next_1 so we don't lose it in memory.
        next_2 = curr_2.next  #  Similarly, save the rest of list 2 in next_2 before overwriting curr_2.next.

        curr_1.next = curr_2  # Point the current node from list 1 directly to the current node from list 2
        if next_1 is None:  #  Suppose list 1 is shorter than list 2
            break
        curr_2.next = next_1  #  Since list 1 still has nodes left, connect the list 2 node back to the next node in list 1

        curr_1 = next_1  #  Move both pointers one step forward to their saved next nodes so the next loop iteration weaves the next pair
        curr_2 = next_2
    return head_1  #  Because list 1 always goes first in a zipper merge, head_1 is still the very first node of the combined list.


# Test cases


class Node:
    def __init__(self, val):
        self.val = val
        self.next = None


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
# a -> x -> b -> y -> c -> z


def print_list(head):
    while head is not None:
        print(head.val)
        head = head.next


print_list(a)
