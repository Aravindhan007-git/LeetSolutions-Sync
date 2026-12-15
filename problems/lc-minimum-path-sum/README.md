# Minimum Path Sum

| Field | Value |
|-------|-------|
| Difficulty | Medium |
| Platform | Leetcode |
| Problem ID | `lc-minimum-path-sum` |
| Topics | Array, Dynamic Programming, Matrix |
| Solved | 2026-12-15 |
| Runtime | 9 ms (beats 75.73649999999999%) |
| Memory | 21.7 MB (beats 43.44949999999997%) |

## Problem Statement

Given a `m x n` `grid` filled with non-negative numbers, find a path from top left to bottom right, which minimizes the sum of all numbers along its path.

**Note:** You can only move either down or right at any point in time.

 

**Example 1:**

**Input:** grid = [[1,3,1],[1,5,1],[4,2,1]]
**Output:** 7
**Explanation:** Because the path 1 &rarr; 3 &rarr; 1 &rarr; 1 &rarr; 1 minimizes the sum.

**Example 2:**

**Input:** grid = [[1,2,3],[4,5,6]]
**Output:** 12

 

**Constraints:**

	- `m == grid.length`

	- `n == grid[i].length`

	- `1 <= m, n <= 200`

	- `0 <= grid[i][j] <= 200`

## Solutions

```Python3
class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        r = len(grid)
        c = len(grid[0])
        dp = [[0]*(c) for _ in range(r)]
        dp[0][0]= grid[0][0]
        for i in range(r):
            for j in range(c):
                if i == 0 and j == 0:
                    continue
                if i == 0:
                    dp[i][j] = dp[0][j-1] + grid[0][j]
                elif j == 0:
                    dp[i][j] = dp[i-1][0] + grid[i][0]
                else:
                    dp[i][j] = grid[i][j] + min(dp[i-1][j], dp[i][j-1])

        return dp[r-1][c-1]
```
