# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        if not head: return
        temp = mid = head

        while temp.next and temp.next.next:
            temp = temp.next.next
            mid = mid.next
        
        # split list, 
        # reverse second half, 
        # use stack
        # stitch together

        # head of second, disconnect lists
        sec = mid.next
        mid.next = None

        # head (first list), sec (second list)
        # now reverse second - use stack to traverse
        # pop to read in reverse
        # and stitch together
        stack = []
        while sec:
            stack.append(sec)
            sec = sec.next

        res = head
        while res and stack:
            nxt = res.next
            n = stack.pop()

            res.next = n
            n.next = nxt
            res = nxt

        if res: res.next = None

        return None

