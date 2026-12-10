class Node:
    def __init__(self, val):
        self.val = val
        self.next = None


# def reverse_list(head):
#     current = head
#     prev = None
#     while current is not None:
#         next_node = current.next
#         current.next = prev
#         prev = current
#         current = next_node
#     return prev


# 2. Two Ways to Write reverse_list Recursively


# Option A: Passing prev as a Default Parameter (Matches Your Exact Logic!)

# This is Structy's preferred recursive solution because it mirrors your exact 3-pointer steps:


def reverse_list(head, prev=None):
    if head is None:
        return prev
    next_node = head.next
    head.next = prev
    return reverse_list(next_node, head)


# Option B: Classic Single-Parameter Recursion (Reversing on the Way Back Up)

# If a problem strictly forbids adding prev=None to the function signature:

"""
def reverse_list(head):
    if head is None or head.next is None:
        return head

    new_head = reverse_list(head.next)  # Reverse everything after head
    head.next.next = head               # Make the next node point back to head
    head.next = None                    # Cut head's old forward pointer
    return new_head

"""
