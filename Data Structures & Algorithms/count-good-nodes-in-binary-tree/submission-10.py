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
        def dfs(root, maxi):
            if not root:
                return
            nonlocal good
            if root.val >= maxi:
                good += 1
            dfs(root.left, max(maxi, root.val))
            dfs(root.right, max(maxi, root.val))
        dfs(root, float('-inf'))
        return good