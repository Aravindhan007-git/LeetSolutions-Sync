class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        n = len(nums)
        app = [False]*(n+1)
        for num in nums:
            app[num] = True

        res = []

        for i in range(1,n+1):
            if not app[i]:
                res.append(i)

        return res