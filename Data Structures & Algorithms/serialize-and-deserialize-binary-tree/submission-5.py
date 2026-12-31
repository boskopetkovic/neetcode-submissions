# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        if not root:
            return "#"
        res = []
        q = collections.deque([root])
        while q:
            node = q.popleft()
            if not node:
                res.append("#")
                continue
            res.append(str(node.val))
            q.append(node.left)
            q.append(node.right)
        return "$".join(res)
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        arr = data.split("$")
        if arr[0] == "#":
            return None
        root = TreeNode(int(arr[0]))
        q = collections.deque([root])
        i = 1
        while q:
            node = q.popleft()
            if arr[i] != "#":
                node.left = TreeNode(int(arr[i]))
                q.append(node.left)
            i += 1
            if arr[i] != "#":
                node.right = TreeNode(int(arr[i]))
                q.append(node.right)
            i += 1
        return root
