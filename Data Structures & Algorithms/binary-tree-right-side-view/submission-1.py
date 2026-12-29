# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        arr = self.levelOrder(root)
        return [row[-1] for row in arr]
    
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        q = collections.deque([root])
        result = []
        while q:
            row = []
            for _ in range(len(q)):
                cur = q.popleft()
                row.append(cur.val)
                if cur.left: q.append(cur.left)
                if cur.right: q.append(cur.right)
            result.append(row)
        return result