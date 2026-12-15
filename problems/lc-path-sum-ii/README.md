# Path Sum II

| Field | Value |
|-------|-------|
| Difficulty | Medium |
| Platform | Leetcode |
| Problem ID | `lc-path-sum-ii` |
| Topics | Backtracking, Tree, Depth-First Search, Binary Tree |
| Solved | 2026-12-15 |
| Runtime | 4 ms (beats 13.831600000000002%) |
| Memory | 23.7 MB (beats 10.498299999999977%) |

## Problem Statement

Given the `root` of a binary tree and an integer `targetSum`, return _all **root-to-leaf** paths where the sum of the node values in the path equals _`targetSum`_. Each path should be returned as a list of the node **values**, not node references_.

A **root-to-leaf** path is a path starting from the root and ending at any leaf node. A **leaf** is a node with no children.

 

**Example 1:**

**Input:** root = [5,4,8,11,null,13,4,7,2,null,null,5,1], targetSum = 22
**Output:** [[5,4,11,2],[5,8,4,5]]
**Explanation:** There are two paths whose sum equals targetSum:
5 + 4 + 11 + 2 = 22
5 + 8 + 4 + 5 = 22

**Example 2:**

**Input:** root = [1,2,3], targetSum = 5
**Output:** []

**Example 3:**

**Input:** root = [1,2], targetSum = 0
**Output:** []

 

**Constraints:**

	- The number of nodes in the tree is in the range `[0, 5000]`.

	- `-1000 <= Node.val <= 1000`

	- `-1000 <= targetSum <= 1000`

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
