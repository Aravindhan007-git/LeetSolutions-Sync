# Palindrome Partitioning

| Field | Value |
|-------|-------|
| Difficulty | Medium |
| Platform | Leetcode |
| Problem ID | `lc-palindrome-partitioning` |
| Topics | String, Dynamic Programming, Backtracking |
| Solved | 2026-12-07 |
| Runtime | 49 ms (beats 30.916899999999924%) |
| Memory | 33.5 MB (beats 74.92280000000004%) |

## Problem Statement

Given a string `s`, partition `s` such that every substring of the partition is a **palindrome**. Return _all possible palindrome partitioning of _`s`.

 

**Example 1:**

**Input:** s = "aab"
**Output:** [["a","a","b"],["aa","b"]]
**Example 2:**

**Input:** s = "a"
**Output:** [["a"]]

 

**Constraints:**

	- `1 <= s.length <= 16`

	- `s` contains only lowercase English letters.

## Solutions

```Python3
class Solution:
    def partition(self, s: str) -> list[list[str]]:
        res = []
        def bt(i,path):
            if i == len(s):
                res.append(path[:])
                return
            for j in range(i+1,len(s)+1):
                x = s[i:j]
                if x == x[::-1]:
                    path.append(x)
                    bt(j,path)
                    path.pop()

        bt(0,[])
        return res
```
