# Top K Frequent Elements

| Field | Value |
|-------|-------|
| Difficulty | Medium |
| Platform | Leetcode |
| Problem ID | `lc-top-k-frequent-elements` |
| Topics | Array, Heap (Priority Queue), Hash Table, Divide and Conquer, Sorting, Bucket Sort, Counting, Quickselect |
| Solved | 2026-12-11 |
| Runtime | 5 ms (beats 58.417%) |
| Memory | 22.8 MB (beats 54.30020000000001%) |

## Problem Statement

Given an integer array `nums` and an integer `k`, return _the_ `k` _most frequent elements_. You may return the answer in **any order**.

 

**Example 1:**

**Input:** nums = [1,1,1,2,2,3], k = 2

**Output:** [1,2]

**Example 2:**

**Input:** nums = [1], k = 1

**Output:** [1]

**Example 3:**

**Input:** nums = [1,2,1,2,1,2,3,1,3,2], k = 2

**Output:** [1,2]

 

**Constraints:**

	- `1 <= nums.length <= 105`

	- `-104 <= nums[i] <= 104`

	- `k` is in the range `[1, the number of unique elements in the array]`.

	- It is **guaranteed** that the answer is **unique**.

 

**Follow up:** Your algorithm's time complexity must be better than `O(n log n)`, where n is the array's size.

## Solutions

```Python3
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        s = {num: 0 for num in set(nums)}
        
        for v in nums:
            s[v] = s[v]+1

        s = dict(sorted(s.items(), key = lambda x: x[1], reverse = True))

        res = list(s.keys())[:k]
        return res
```
