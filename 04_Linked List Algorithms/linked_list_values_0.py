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


def linked_list_values(head):
    list_of_nodes = []
    while head is not None:
        list_of_nodes.append(head.val)
        head = head.next
    return list_of_nodes


print(linked_list_values(a))
