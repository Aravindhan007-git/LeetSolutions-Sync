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
