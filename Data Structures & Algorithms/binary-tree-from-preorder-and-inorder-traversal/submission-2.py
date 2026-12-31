# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        mapa = {val:ide for ide, val in enumerate(inorder)}
        prefix = 0
        def dfs(left, right):
            if left > right:
                return None
            nonlocal prefix
            value = preorder[prefix]
            root = TreeNode(value)
            prefix += 1
            middle = mapa[value]
            root.left = dfs(left, middle - 1)
            root.right = dfs(middle + 1, right)
            return root
        return dfs(0, len(preorder) - 1)