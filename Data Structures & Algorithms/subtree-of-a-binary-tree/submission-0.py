# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        stack = [root]
        i = 0
        while i < len(stack):
            if stack[i].left:
                stack.append(stack[i].left)
            if stack[i].right:
                stack.append(stack[i].right)
            if stack[i].val == subRoot.val:
                if self.dive(stack[i], subRoot):
                    return True
            i += 1
        
        return False
    

    
    def dive(self, tree1, tree2):
        if not tree1 and not tree2:
            return True
        if not tree1 or not tree2:
            return False
        if tree1.val != tree2.val:
            return False
        left = self.dive(tree1.left, tree2.left)
        right = self.dive(tree1.right, tree2.right)

        if left and right:
            return True
        return False
        