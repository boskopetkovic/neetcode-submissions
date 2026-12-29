# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        q = collections.deque([(root, 1)])
        depth = collections.defaultdict(list)
        def bfs():
            nonlocal q
            nonlocal depth
            node = q.popleft()
            depth[node[1]].append(node[0].val)
            if node[0].left: q.append((node[0].left, node[1] + 1))
            if node[0].right: q.append((node[0].right, node[1] + 1))
            if q: bfs()
        bfs()
        return [level for level in depth.values()]