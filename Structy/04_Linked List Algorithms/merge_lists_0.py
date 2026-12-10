class Node:
    def __init__(self, val):
        self.val = val
        self.next = None


def merge_lists(head_1, head_2):
    dummy = Node(0)
    tail = dummy  # Pointer to build the new list

    while head_1 is not None and head_2 is not None:
        if head_1.val <= head_2.val:
            tail.next = head_1
            head_1 = head_1.next
        else:
            tail.next = head_2
            head_2 = head_2.next
        tail = tail.next  # Advance the tail pointer
    tail.next = (
        head_1 if head_1 is not None else head_2
    )  # Attach whatever remains from either list
    return dummy.next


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
