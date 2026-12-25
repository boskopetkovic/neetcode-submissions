class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head is None or head.next is None:
            return head
        cur = head
        prev = None
        while cur:
            after = cur.next
            cur.next = prev
            prev = cur
            cur = after
        head = prev
        return head
        