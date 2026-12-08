class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        ma = nums[0]
        current = nums[0]
        for i in range(1,len(nums)):
            current = max(nums[i],current+nums[i])
            ma = max(ma,current)

        return ma