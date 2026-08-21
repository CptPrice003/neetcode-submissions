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

        dummy = Node(0)

        cur = dummy
        p1 = head
        p2 = head
        map = {}

        while p1:

            cur.next = Node(p1.val)
        
            cur = cur.next
            map[p1] = cur 
            p1 = p1.next

        cur = dummy.next

        while p2:

            ori = p2.random
            cur.random = None if ori is None else map[ori]
            p2 = p2.next
            cur = cur.next
            

        return dummy.next



        
        
        