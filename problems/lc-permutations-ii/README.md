# Permutations II

| Field | Value |
|-------|-------|
| Difficulty | Medium |
| Platform | Leetcode |
| Problem ID | `lc-permutations-ii` |
| Topics | Array, Backtracking, Sorting |
| Solved | 2026-12-02 |
| Runtime | 663 ms (beats 5.0081999999999995%) |
| Memory | 41.3 MB (beats 11.712399999999981%) |

## Problem Statement

Given a collection of numbers, `nums`, that might contain duplicates, return _all possible unique permutations **in any order**._

 

**Example 1:**

**Input:** nums = [1,1,2]
**Output:**
[[1,1,2],
 [1,2,1],
 [2,1,1]]

**Example 2:**

**Input:** nums = [1,2,3]
**Output:** [[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]

 

**Constraints:**

	- `1 <= nums.length <= 8`

	- `-10 <= nums[i] <= 10`

## Solutions

```Python3
class Solution:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:
        res = []
        def per(l,path):
            if len(l) == 0:
                res.append(path)
                return
            for i in range(len(l)):
                per(l[:i]+l[i+1:],path+[l[i]])
        per(nums,[])
        ans = []
        for v in res:
            if v not in ans:
                ans.append(v)

        return ans

```
