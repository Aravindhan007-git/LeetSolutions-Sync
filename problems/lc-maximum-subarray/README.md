# Maximum Subarray

| Field | Value |
|-------|-------|
| Difficulty | Medium |
| Platform | Leetcode |
| Problem ID | `lc-maximum-subarray` |
| Topics | Array, Divide and Conquer, Dynamic Programming |
| Solved | 2026-12-08 |
| Runtime | 45 ms (beats 29.959600000000002%) |
| Memory | 30.9 MB (beats 98.2541%) |

## Problem Statement

Given an integer array `nums`, find the subarray with the largest sum, and return _its sum_.

 

**Example 1:**

**Input:** nums = [-2,1,-3,4,-1,2,1,-5,4]
**Output:** 6
**Explanation:** The subarray [4,-1,2,1] has the largest sum 6.

**Example 2:**

**Input:** nums = [1]
**Output:** 1
**Explanation:** The subarray [1] has the largest sum 1.

**Example 3:**

**Input:** nums = [5,4,-1,7,8]
**Output:** 23
**Explanation:** The subarray [5,4,-1,7,8] has the largest sum 23.

 

**Constraints:**

	- `1 <= nums.length <= 105`

	- `-104 <= nums[i] <= 104`

 

**Follow up:** If you have figured out the `O(n)` solution, try coding another solution using the **divide and conquer** approach, which is more subtle.

## Solutions

```Python3
class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        ma = nums[0]
        current = nums[0]
        for i in range(1,len(nums)):
            current = max(nums[i],current+nums[i])
            ma = max(ma,current)

        return ma
```
