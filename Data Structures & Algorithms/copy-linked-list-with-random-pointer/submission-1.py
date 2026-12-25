"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        
        if not head: return 

        # map node to copy of node
        # do 1 pass to seed the map
        # do a pass to connect
        hmap = {}
        curr = head
        while curr:
            hmap[curr] = Node(x=curr.val)
            curr = curr.next

        curr = head
        while curr:
            new_curr = hmap[curr]
            new_curr.next = hmap.get(curr.next)
            new_curr.random = hmap.get(curr.random)
            curr = curr.next

        return hmap[head]


