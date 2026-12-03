# Subsets

| Field | Value |
|-------|-------|
| Difficulty | Medium |
| Platform | Leetcode |
| Problem ID | `lc-subsets` |
| Topics | Array, Backtracking, Bit Manipulation |
| Solved | 2026-12-03 |
| Runtime | 0 ms (beats 100%) |
| Memory | 19.2 MB (beats 89.21100000000001%) |

## Problem Statement

Given an integer array `nums` of **unique** elements, return _all possible_ _subsets_ _(the power set)_.

The solution set **must not** contain duplicate subsets. Return the solution in **any order**.

 

**Example 1:**

**Input:** nums = [1,2,3]
**Output:** [[],[1],[2],[1,2],[3],[1,3],[2,3],[1,2,3]]

**Example 2:**

**Input:** nums = [0]
**Output:** [[],[0]]

 

**Constraints:**

	- `1 <= nums.length <= 10`

	- `-10 <= nums[i] <= 10`

	- All the numbers of `nums` are **unique**.

## Solutions

```Python3
class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        res = []
        def bt(st,path):
            res.append(path[:])

            for i in range(st,len(nums)):
                path.append(nums[i])

                bt(i+1,path)

                path.pop()

        bt(0,[])
        return res


```
