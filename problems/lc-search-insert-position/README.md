# Search Insert Position

| Field | Value |
|-------|-------|
| Difficulty | Easy |
| Platform | Leetcode |
| Problem ID | `lc-search-insert-position` |
| Topics | Array, Binary Search |
| Solved | 2026-12-06 |
| Runtime | 0 ms (beats 100%) |
| Memory | 19.8 MB (beats 49.3615%) |

## Problem Statement

Given a sorted array of distinct integers and a target value, return the index if the target is found. If not, return the index where it would be if it were inserted in order.

You must write an algorithm with `O(log n)` runtime complexity.

 

**Example 1:**

**Input:** nums = [1,3,5,6], target = 5
**Output:** 2

**Example 2:**

**Input:** nums = [1,3,5,6], target = 2
**Output:** 1

**Example 3:**

**Input:** nums = [1,3,5,6], target = 7
**Output:** 4

 

**Constraints:**

	- `1 <= nums.length <= 104`

	- `-104 <= nums[i] <= 104`

	- `nums` contains **distinct** values sorted in **ascending** order.

	- `-104 <= target <= 104`

## Solutions

```Python3
class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        n = len(nums)
        i = 0
        f = False
        while i < n:
            if nums[i] == target:
                return i
            elif nums[i] > target:
                return i
            i+=1
        return i
```
