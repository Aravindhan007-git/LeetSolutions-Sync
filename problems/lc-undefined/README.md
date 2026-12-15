# lc-undefined

| Field | Value |
|-------|-------|
| Difficulty | Unknown |
| Platform | Leetcode |
| Problem ID | `lc-undefined` |
| Solved | 2026-12-15 |
| Runtime | 4 ms (beats 13.831600000000002%) |
| Memory | 23.7 MB (beats 10.498299999999977%) |

## Solutions

```Python3
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> list[list[int]]:
        res = []
        def path(root,x):
            if root is None:
                return 
            if root.left is None and root.right is None:
                x.append(root.val)
                if  sum(x) == targetSum:
                    res.append(x)
                    return
    
            if root.left:
                path(root.left, x + [root.val])
            if root.right:
                path(root.right, x + [root.val])
            return
        path(root, [])
        return res
```
