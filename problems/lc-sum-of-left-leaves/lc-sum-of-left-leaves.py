# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumOfLeftLeaves(self, root: TreeNode | None) -> int:
        def tree(root):
            if not root:
                return 0
            s = 0
            if root.left and root.left.left is None and root.left.right is None:
                s += root.left.val
            return s + tree(root.left) + tree(root.right)
        return tree(root)