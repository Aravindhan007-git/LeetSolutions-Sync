# lc-undefined

| Field | Value |
|-------|-------|
| Difficulty | Unknown |
| Platform | Leetcode |
| Problem ID | `lc-undefined` |
| Solved | 2026-12-03 |
| Runtime | 0 ms (beats 100%) |
| Memory | 19.2 MB (beats 88.0849%) |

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
