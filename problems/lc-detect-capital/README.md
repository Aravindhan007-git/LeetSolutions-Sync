# Detect Capital

| Field | Value |
|-------|-------|
| Difficulty | Easy |
| Platform | Leetcode |
| Problem ID | `lc-detect-capital` |
| Topics | String |
| Solved | 2026-12-12 |
| Runtime | 0 ms (beats 100%) |
| Memory | 19.1 MB (beats 64.63199999999999%) |

## Problem Statement

We define the usage of capitals in a word to be right when one of the following cases holds:

	- All letters in this word are capitals, like `"USA"`.

	- All letters in this word are not capitals, like `"leetcode"`.

	- Only the first letter in this word is capital, like `"Google"`.

Given a string `word`, return `true` if the usage of capitals in it is right.

 

**Example 1:**

**Input:** word = "USA"
**Output:** true
**Example 2:**

**Input:** word = "FlaG"
**Output:** false

 

**Constraints:**

	- `1 <= word.length <= 100`

	- `word` consists of lowercase and uppercase English letters.

## Solutions

```Python3
class Solution:
    def detectCapitalUse(self, word: str) -> bool:
        word = list(word)
        n = len(word)
        f = True
        cl = 0
        for i in range(n):
            if i == 0 and (ord(word[i]) >= 65 and ord(word[i]) <= 90):
                cl += 1
                f = True
            elif i > 0 and (ord(word[i]) >= 65 and ord(word[i]) <= 90):
                cl += 1
                f = False
        if cl == n:
            return True
        else:
            return f
```
