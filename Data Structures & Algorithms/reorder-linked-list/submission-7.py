# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow, fast = head, head
        prev = None
        while fast:
            prev = slow
            slow = slow.next
            fast = fast.next
            if not fast:
                break
            fast = fast.next
        prev.next = None

        def reverse(head: ListNode):
            cur, prev = head, None
            while cur:
                temp = cur.next
                cur.next = prev
                prev = cur
                cur = temp
            return prev
        
        right = reverse(slow)
        left = head
        while right and left:
            temp = left.next
            left.next = right
            right = right.next
            left = left.next
            left.next = temp
            left = left.next
        
        
        

        
        