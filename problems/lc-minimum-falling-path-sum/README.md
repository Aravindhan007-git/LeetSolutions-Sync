# Minimum Falling Path Sum

| Field | Value |
|-------|-------|
| Difficulty | Medium |
| Platform | Leetcode |
| Problem ID | `lc-minimum-falling-path-sum` |
| Topics | Array, Dynamic Programming, Matrix |
| Solved | 2026-12-04 |
| Runtime | 17 ms (beats 54.10799999999998%) |
| Memory | 20.1 MB (beats 46.07700000000001%) |

## Problem Statement

Given an `n x n` array of integers `matrix`, return _the **minimum sum** of any **falling path** through_ `matrix`.

A **falling path** starts at any element in the first row and chooses the element in the next row that is either directly below or diagonally left/right. Specifically, the next element from position `(row, col)` will be `(row + 1, col - 1)`, `(row + 1, col)`, or `(row + 1, col + 1)`.

 

**Example 1:**

**Input:** matrix = [[2,1,3],[6,5,4],[7,8,9]]
**Output:** 13
**Explanation:** There are two falling paths with a minimum sum as shown.

**Example 2:**

**Input:** matrix = [[-19,57],[-40,-5]]
**Output:** -59
**Explanation:** The falling path with a minimum sum is shown.

 

**Constraints:**

	- `n == matrix.length == matrix[i].length`

	- `1 <= n <= 100`

	- `-100 <= matrix[i][j] <= 100`

## Solutions

```Python3
class Solution:
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        r = len(matrix)
        c = len(matrix[0])
        dp = [[0]*(c) for _ in range(r)]
        dp[0] = matrix[0]
        for i in range(1,r):
            for j in range(c):
                x = []
                if j>0:
                    x.append(dp[i-1][j-1])
                x.append(dp[i-1][j])
                if j<c-1:
                    x.append(dp[i-1][j+1])
                dp[i][j] = matrix[i][j]+min(x)

        return min(dp[-1])
```
