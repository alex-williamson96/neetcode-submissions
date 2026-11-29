from collections import deque
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# class Solution:
#     def maxDepth(self, root: Optional[TreeNode]) -> int:
#         if root is None:
#             return 0
#         return 1 + max(self.maxDepth(root.left),self.maxDepth(root.right))

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        dq = deque([root])
        depth = 0
        while dq and root:
            length = len(dq)
            depth += 1
            for _ in range(length):
                val = dq.popleft()
                if val and val.left:
                    dq.append(val.left)
                if val and val.right:
                    dq.append(val.right)
        return depth
        