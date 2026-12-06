class Node:
    def __init__(self, val):
        self.val = val
        self.next = None


a = Node("A")
b = Node("B")
c = Node("C")
d = Node("D")

a.next = b
b.next = c
c.next = d


def print_val(head):
    while head is not None:
        print(head.val)
        head = head.next


# def print_val(head):
#     if head is None:
#         return
#     print(head.val)
#     print_val(head.next)


print_val(a)
