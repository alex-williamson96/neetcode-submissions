# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.best = 0
        self.dive(root)
        return self.best
    def dive(self, root):
        if root is None:
            return 0
        left = self.dive(root.left)
        right = self.dive(root.right)
        self.best = max(self.best, left + right)
        return 1 + max(left,right)