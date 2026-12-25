# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = prev = ListNode(0)
        carry = 0
        while l1 or l2:
            if l1 is None:
                sum = l2.val + carry
                carry = 0
                l2 = l2.next
            elif l2 is None:
                sum = l1.val + carry
                carry = 0
                l1 = l1.next
            else:
                sum = l1.val + l2.val + carry
                carry = 0
                l1 = l1.next
                l2 = l2.next
            if sum > 9:
                sum = sum % 10
                carry = 1
            new = ListNode(sum)
            prev.next = new
            prev = prev.next
        if carry != 0:
            new = ListNode(carry)
            prev.next = new
        return dummy.next
