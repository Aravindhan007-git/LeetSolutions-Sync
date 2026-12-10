# Find All Numbers Disappeared in an Array

| Field | Value |
|-------|-------|
| Difficulty | Easy |
| Platform | Leetcode |
| Problem ID | `lc-find-all-numbers-disappeared-in-an-array` |
| Topics | Array, Hash Table |
| Solved | 2026-12-10 |
| Runtime | 12 ms (beats 99.85740000000001%) |
| Memory | 31.2 MB (beats 28.30660000000004%) |

## Problem Statement

Given an array `nums` of `n` integers where `nums[i]` is in the range `[1, n]`, return _an array of all the integers in the range_ `[1, n]` _that do not appear in_ `nums`.

 

**Example 1:**

**Input:** nums = [4,3,2,7,8,2,3,1]
**Output:** [5,6]
**Example 2:**

**Input:** nums = [1,1]
**Output:** [2]

 

**Constraints:**

	- `n == nums.length`

	- `1 <= n <= 105`

	- `1 <= nums[i] <= n`

 

**Follow up:** Could you do it without extra space and in `O(n)` runtime? You may assume the returned list does not count as extra space.

## Solutions

```Python3
class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        n = len(nums)
        app = [False]*(n+1)
        for num in nums:
            app[num] = True

        res = []

        for i in range(1,n+1):
            if not app[i]:
                res.append(i)

        return res
```
