# Daily Temperatures

| Field | Value |
|-------|-------|
| Difficulty | Medium |
| Platform | Leetcode |
| Problem ID | `lc-daily-temperatures` |
| Topics | Array, Stack |
| Solved | 2026-12-05 |
| Runtime | 95 ms (beats 56.46519999999997%) |
| Memory | 28.1 MB (beats 73.44220000000001%) |

## Problem Statement

Given an array of integers `temperatures` represents the daily temperatures, return _an array_ `answer` _such that_ `answer[i]` _is the number of days you have to wait after the_ `ith` _day to get a warmer temperature_. If there is no future day for which this is possible, keep `answer[i] == 0` instead.

 

**Example 1:**

**Input:** temperatures = [73,74,75,71,69,72,76,73]
**Output:** [1,1,4,2,1,1,0,0]
**Example 2:**

**Input:** temperatures = [30,40,50,60]
**Output:** [1,1,1,0]
**Example 3:**

**Input:** temperatures = [30,60,90]
**Output:** [1,1,0]

 

**Constraints:**

	- `1 <= temperatures.length <= 105`

	- `30 <= temperatures[i] <= 100`

## Solutions

```Python3
class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        n = len(temperatures)
        dp = [0]*n
        stack = []
        for i in range(n):
            while stack and temperatures[i] > temperatures[stack[-1]]:
                v = stack.pop()
                dp[v] = i-v
            stack.append(i)
        return dp
             
```
