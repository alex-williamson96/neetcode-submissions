# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        self.balanced = True
        self.dive(root)
        return self.balanced
    def dive(self, root):
        if root is None:
            return 0
        left = self.dive(root.left)
        right = self.dive(root.right)
        if abs(left - right) > 1:
            self.balanced = False
        return 1 + max(left, right)
        
