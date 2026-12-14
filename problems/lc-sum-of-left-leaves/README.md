# Sum of Left Leaves

| Field | Value |
|-------|-------|
| Difficulty | Easy |
| Platform | Leetcode |
| Problem ID | `lc-sum-of-left-leaves` |
| Topics | Tree, Depth-First Search, Breadth-First Search, Binary Tree |
| Solved | 2026-12-14 |
| Runtime | 0 ms (beats 100%) |
| Memory | 19.4 MB (beats 31.274100000000008%) |

## Problem Statement

Given the `root` of a binary tree, return _the sum of all left leaves._

A **leaf** is a node with no children. A **left leaf** is a leaf that is the left child of another node.

 

**Example 1:**

**Input:** root = [3,9,20,null,null,15,7]
**Output:** 24
**Explanation:** There are two left leaves in the binary tree, with values 9 and 15 respectively.

**Example 2:**

**Input:** root = [1]
**Output:** 0

 

**Constraints:**

	- The number of nodes in the tree is in the range `[1, 1000]`.

	- `-1000 <= Node.val <= 1000`

## Solutions

```Python3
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
```
