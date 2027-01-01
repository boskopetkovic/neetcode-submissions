# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not root:
            return False
        if self.same(root, subRoot):
            return True
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)
    
    def same(self, root: Optional[TreeNode], sroot: Optional[TreeNode])->bool:
        if not root and not sroot:
            return True
        if not root or not sroot or root.val != sroot.val:
            return False
        return self.same(root.left, sroot.left) and self.same(root.right, sroot.right)