# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        # start sptr before head.
        # use 2 ptr system, but with dist
        # apart of 'n' 
        # fptr at head
        temp = ListNode(val=0, next=head)
        sptr, fptr = temp, head

        # advance fptr by n
        while n:
            fptr = fptr.next
            n -= 1
        
        # advance until fptr off end, at None,
        # so sptr right before our target
        while fptr:
            sptr, fptr = sptr.next, fptr.next

        # just skip, detach, the target
        sptr.next = sptr.next.next

        # return new head node, but if N == n, we've bypased head
        return temp.next

            
