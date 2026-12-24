# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        if not head or not head.next: return False
        fptr, sptr = head, head

        while fptr and fptr.next:
            sptr = sptr.next
            fptr = fptr.next.next
            if fptr == sptr: return True

        return False
