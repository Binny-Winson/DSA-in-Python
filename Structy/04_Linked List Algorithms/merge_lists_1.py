# Write a function, merge_lists, that takes in the head of two sorted linked lists as arguments. The function should
# merge the two lists together into single sorted linked list. The function should return the head of the merged
# linked list.

# Do this in-place, by mutating the original Nodes.

# You may assume that both input lists are non-empty and contain increasing sorted numbers.

# n = length of list 1
# m = length of list 2
# Time: O(min(n, m))
# Space: O(1)


class Node:
    def __init__(self, val):
        self.val = val
        self.next = None


def merge_lists(head_1, head_2):
    dummy = Node(0)
    tail = dummy

    while head_1 is not None and head_2 is not None:
        if head_1.val < head_2.val:
            tail.next = head_1
            head_1 = head_1.next
        else:
            tail.next = head_2
            head_2 = head_2.next
        tail = tail.next
    tail.next = head_1 if head_1 is not None else head_2
    return dummy.next


"""
tail.next = head_1 if head_1 is not None else head_2

the above line is basically the condensed version of 

if head_1 is not None:
    tail.next = head_1
elif head_2 is not none:
    tail.head = head_2
"""

a = Node(5)
b = Node(7)
c = Node(10)
d = Node(12)
e = Node(20)
f = Node(28)
a.next = b
b.next = c
c.next = d
d.next = e
e.next = f
# 5 -> 7 -> 10 -> 12 -> 20 -> 28

q = Node(6)
r = Node(8)
s = Node(9)
t = Node(25)
q.next = r
r.next = s
s.next = t
# 6 -> 8 -> 9 -> 25


def print_list(head):
    while head is not None:
        print(f"{head.val} -> ", end="")
        head = head.next
    print("None")


print_list(merge_lists(a, q))
# 5 -> 6 -> 7 -> 8 -> 9 -> 10 -> 12 -> 20 -> 25 -> 28
