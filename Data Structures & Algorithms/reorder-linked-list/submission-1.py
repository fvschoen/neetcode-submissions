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
        # now reverse second 
        # O(1) space by reverse in place
        
        prev, curr = None, sec
        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        
        # stich together, alternating 
        # O(1) spce 
        sec, res = prev, head
        while res and sec:
            res_next, sec_next = res.next, sec.next

            res.next, sec.next = sec, res_next

            sec, res = sec_next, res_next

        return None

