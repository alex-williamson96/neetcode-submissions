# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return root
        stack = [root]
        i = 0
        while i < len(stack):
            val = stack[i]
            left = val.left
            right = val.right
            if left:
                stack.append(left)
            if right:
                stack.append(right)
            val.left = right
            val.right = left
            i += 1



        return root
        