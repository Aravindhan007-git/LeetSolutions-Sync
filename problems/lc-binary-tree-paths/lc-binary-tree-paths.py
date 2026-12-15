# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def binaryTreePaths(self, root: TreeNode | None) -> list[str]:
        res = []
        def rtl(root, x):
            nonlocal res
            if root is None:
                return
            if root.left is None and root.right is None:
                x.append(f"{root.val}")
                res.append("".join(x))
                return
            if root.left:
                rtl(root.left, x + [f"{root.val}->"])
            if root.right:
                rtl(root.right, x + [f"{root.val}->"])
            return
        rtl(root, [])
        return res