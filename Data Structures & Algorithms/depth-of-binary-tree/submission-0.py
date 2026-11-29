# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if root:
            return self.dive(root, 1)
        return 0
    
    def dive(self, root, count):
        l = count
        r = count
        if root.left:
            l = self.dive(root.left, l + 1)
        if root.right:
            r = self.dive(root.right, r + 1)
        return max(l, r)
        