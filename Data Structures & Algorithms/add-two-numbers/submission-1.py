# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        
        carry = 0
        res1, res2 = l1, l2

        while l1 or l2:

            l1val = l1.val if l1 else 0
            l2val = l2.val if l2 else 0

            sum_ = l1val + l2val + carry
            digit = sum_ % 10
            carry = sum_ // 10

            if l1: 
                l1.val = digit
                l1 = l1.next
                res = res1
            if l2: 
                l2.val = digit
                l2 = l2.next
                res = res2

        if carry:
            carry_node = ListNode(val=carry, next=None)
            temp = res
            while temp.next:
                temp = temp.next
            temp.next = carry_node

        return res


            


