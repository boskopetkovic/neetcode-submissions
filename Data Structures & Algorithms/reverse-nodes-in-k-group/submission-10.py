# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        def reversePart(cur):
            prev = None
            while cur:
                after = cur.next
                cur.next = prev
                prev = cur
                cur = after
            return prev #beggining of the reversed 
        if head is None:
            return None
        last = head
        for _ in range(k-1):
            if last.next is None:
                return head
            last = last.next
        backHead = last.next
        last.next = None
        beggining = reversePart(head)
        backHead = self.reverseKGroup(backHead, k)
        head.next = backHead
        return beggining
        