# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True
        def traverse(node):
            if not node:
                return 0
            left, right = traverse(node.left), traverse(node.right)
            if abs(left - right) > 1:
                return float('-inf')
            return 1 + max(left, right)
        return traverse(root) >= 0