# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if head is None:
            return
        middle = head
        fast = head.next 
        while fast and fast.next:
            middle = middle.next 
            fast = fast.next.next
        head2 = middle.next
        middle.next = None
        dummy2 = new =ListNode(0)
        cur = head2
        prev = None
        while cur: #reverse
            after = cur.next
            cur.next = prev
            prev = cur
            cur = after
        head2 = prev
        while head and head2:
            new.next = head
            head = head.next
            new = new.next
            new.next = head2
            head2 = head2.next
            new = new.next
        new.next = head or head2
        head = dummy2.next
        