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
        good = []
        def bfs(node, curMax):
            nonlocal good
            if node.val >= curMax:
                good.append(node.val)
            if node.left: bfs(node.left, max(node.val, curMax))
            if node.right: bfs(node.right, max(node.val, curMax))
        bfs(root, root.val)
        return len(good)