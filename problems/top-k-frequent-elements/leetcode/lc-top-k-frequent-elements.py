class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        s = {num: 0 for num in set(nums)}
        
        for v in nums:
            s[v] = s[v]+1

        s = dict(sorted(s.items(), key = lambda x: x[1], reverse = True))

        res = list(s.keys())[:k]
        return res