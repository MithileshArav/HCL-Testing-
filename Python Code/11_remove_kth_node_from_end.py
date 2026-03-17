# Problem: One-Pass Removal of k-th Node from End
# Platform: HackerRank
# Concept: Linked List, Two Pointers
#
# Remove the k-th node from the end of a linked list in
# a single pass using fast and slow pointer technique.

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def remove_kth_from_end(head, k):
    dummy = ListNode(0)
    dummy.next = head
    fast = slow = dummy
    for _ in range(k + 1):
        fast = fast.next
    while fast:
        fast = fast.next
        slow = slow.next
    slow.next = slow.next.next
    return dummy.next

def list_to_arr(head):
    result = []
    while head:
        result.append(head.val)
        head = head.next
    return result

def arr_to_list(arr):
    dummy = ListNode(0)
    cur = dummy
    for v in arr:
        cur.next = ListNode(v)
        cur = cur.next
    return dummy.next

if __name__ == "__main__":
    head = arr_to_list([1, 2, 3, 4, 5])
    new_head = remove_kth_from_end(head, 2)
    print(list_to_arr(new_head))   # [1, 2, 3, 5]

    head2 = arr_to_list([1])
    new_head2 = remove_kth_from_end(head2, 1)
    print(list_to_arr(new_head2))  # []
