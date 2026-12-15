# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: TreeNode | None, targetSum: int) -> bool:
        def path(root,s):
            if root is None:
                return False
            if root.left is None and root.right is None:
                return s + root.val == targetSum
            if path(root.left,s+root.val):
                return True
            if path(root.right,s+root.val):
                return True
            return False
        return path(root,0)