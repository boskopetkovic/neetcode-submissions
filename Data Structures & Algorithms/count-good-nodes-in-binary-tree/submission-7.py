# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        if not root:
            return 0
        good = 0
        q = collections.deque([(root,float('-inf'))])
        while q:
            for _ in range(len(q)):
                node, curMax = q.popleft()
                if node.val >= curMax:
                    good += 1
                curMax = max(curMax, node.val)
                if node.left: q.append((node.left, curMax))
                if node.right: q.append((node.right, curMax)) 
        return good