# Longest Substring Without Repeating Characters

| Field | Value |
|-------|-------|
| Difficulty | Medium |
| Platform | Leetcode |
| Problem ID | `lc-longest-substring-without-repeating-characters` |
| Topics | String, Hash Table, Sliding Window |
| Solved | 2026-12-06 |
| Runtime | 433 ms (beats 11.806900000000208%) |
| Memory | 21.5 MB (beats 10.534000000000002%) |

## Problem Statement

Given a string `s`, find the length of the **longest** **substring** without duplicate characters.

 

**Example 1:**

**Input:** s = "abcabcbb"
**Output:** 3
**Explanation:** The answer is "abc", with the length of 3. Note that `"bca"` and `"cab"` are also correct answers.

**Example 2:**

**Input:** s = "bbbbb"
**Output:** 1
**Explanation:** The answer is "b", with the length of 1.

**Example 3:**

**Input:** s = "pwwkew"
**Output:** 3
**Explanation:** The answer is "wke", with the length of 3.
Notice that the answer must be a substring, "pwke" is a subsequence and not a substring.

 

**Constraints:**

	- `0 <= s.length <= 105`

	- `s` consists of English letters, digits, symbols and spaces.

## Solutions

```Python3
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        if not s:
            return 0
        l = []
        c = 0
        ma = 0
        s = list(s)
        
        dp = [0] * n
        dp[0] = 1
        l.append(s[0])
        for i in range(1,n):
            if s[i] not in l:
                dp[i] = dp[i-1]+1
                l.append(s[i])
            else:
                while s[i] in l:
                    l.pop(0)
                l.append(s[i])
                dp[i] = len(l)

        return max(dp)
```
