# Binary Tree Paths

| Field | Value |
|-------|-------|
| Difficulty | Easy |
| Platform | Leetcode |
| Problem ID | `lc-binary-tree-paths` |
| Topics | String, Backtracking, Tree, Depth-First Search, Binary Tree |
| Solved | 2026-12-15 |
| Runtime | 0 ms (beats 100%) |
| Memory | 19.2 MB (beats 80.8404%) |

## Problem Statement

You are given the `root` of a binary tree.

Return all **root-to-leaf** paths_ _in **any order**.

A **leaf** is a node with no children.

 

**Example 1:**

**Input:** root = [1,2,3,null,5]
**Output:** ["1->2->5","1->3"]

**Example 2:**

**Input:** root = [1]
**Output:** ["1"]

 

**Constraints:**

	- The number of nodes in the tree is in the range `[1, 100]`.

	- `-100 <= Node.val <= 100`

## Solutions

```Python3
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
```
