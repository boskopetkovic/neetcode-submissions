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
        hashMap = {None:None}
        temp = head
        while temp:
            copy = Node(temp.val)
            hashMap[temp] = copy
            temp = temp.next
        temp = head
        while temp:
            copy = hashMap[temp]
            copy.next = hashMap[temp.next]
            copy.random = hashMap[temp.random]
            temp = temp.next
        return hashMap[head]