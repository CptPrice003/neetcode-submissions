# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        
        
        slow = head
        fast = head

        while fast and fast.next:

            slow = slow.next
            fast = fast.next.next

        p1 = head
        p2 = slow 

        cur = slow
        prev = None


        while cur:

            next = cur.next
            cur.next = prev
            prev= cur
            cur = next

        p2 = prev
        n1 = p1
        n2 = p2

        while p1 and p2:

            p1 = n1
            p2 = n2

            if p1:

                n1 = p1.next
                p1.next = p2
                p1 = n1

            if p2:

                n2 = p2.next
                p2.next = p1
                


