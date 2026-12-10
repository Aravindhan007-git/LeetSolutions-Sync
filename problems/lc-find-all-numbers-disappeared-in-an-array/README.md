# Find All Numbers Disappeared in an Array

| Field | Value |
|-------|-------|
| Difficulty | Easy |
| Platform | Leetcode |
| Problem ID | `lc-find-all-numbers-disappeared-in-an-array` |
| Topics | Array, Hash Table |
| Solved | 2026-12-10 |
| Runtime | 92 ms (beats 5.337000000000008%) |
| Memory | 37.3 MB (beats 10.859700000000041%) |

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
        nums.sort()
        n = len(nums)
        s = {num:0 for num in range(1,n+1)}
        for v in nums:
            s[v]+=1
        res = []
        for v in s:
            if s.get(v,0) == 0:
                res.append(v)
        return res

```
