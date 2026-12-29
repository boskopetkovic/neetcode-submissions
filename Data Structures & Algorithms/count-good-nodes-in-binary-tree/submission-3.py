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
        def bfs(node, curMax):
            nonlocal good
            if node.val >= curMax:
                good += 1
            if node.left: bfs(node.left, max(node.val, curMax))
            if node.right: bfs(node.right, max(node.val, curMax))
        bfs(root, root.val)
        return good