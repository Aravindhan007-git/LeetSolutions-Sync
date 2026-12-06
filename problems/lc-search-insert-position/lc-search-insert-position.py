class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        n = len(nums)
        i = 0
        f = False
        while i < n:
            if nums[i] == target or nums[i] > target:
                return i
            i+=1
        return i