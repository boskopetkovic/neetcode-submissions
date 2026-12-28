# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return None
        temp = root
        def invert(temp):
            if not temp:
                return
            holding = temp.left
            temp.left = temp.right
            temp.right = holding
            invert(temp.left)
            invert (temp.right)
        invert(temp)
        return root
            