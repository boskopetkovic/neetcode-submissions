# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        def treverse(temp, depth):
            if not temp:
                return depth
            depth += 1
            return max(treverse(temp.left, depth), treverse(temp.right, depth))
        return treverse(root, 0)