# Construct Binary Tree from Preorder and Inorder Traversal

| Field | Value |
|-------|-------|
| Difficulty | Medium |
| Platform | Leetcode |
| Problem ID | `lc-construct-binary-tree-from-preorder-and-inorder-traversal` |
| Topics | Tree, Array, Hash Table, Divide and Conquer, Binary Tree |
| Solved | 2026-12-04 |
| Runtime | 103 ms (beats 30.874300000000034%) |
| Memory | 90.8 MB (beats 15.109800000000018%) |

## Problem Statement

Given two integer arrays `preorder` and `inorder` where `preorder` is the preorder traversal of a binary tree and `inorder` is the inorder traversal of the same tree, construct and return _the binary tree_.

 

**Example 1:**

**Input:** preorder = [3,9,20,15,7], inorder = [9,3,15,20,7]
**Output:** [3,9,20,null,null,15,7]

**Example 2:**

**Input:** preorder = [-1], inorder = [-1]
**Output:** [-1]

 

**Constraints:**

	- `1 <= preorder.length <= 3000`

	- `inorder.length == preorder.length`

	- `-3000 <= preorder[i], inorder[i] <= 3000`

	- `preorder` and `inorder` consist of **unique** values.

	- Each value of `inorder` also appears in `preorder`.

	- `preorder` is **guaranteed** to be the preorder traversal of the tree.

	- `inorder` is **guaranteed** to be the inorder traversal of the tree.

## Solutions

```Python3
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        def build(preorder,inorder):
            if not preorder or not inorder:
                return None

            root = TreeNode(preorder[0])
            mid = inorder.index(preorder[0])

            root.left = build(preorder[1:mid+1],inorder[:mid])
            root.right = build(preorder[mid+1:],inorder[mid+1:])

            return root
        return build(preorder,inorder)
```
