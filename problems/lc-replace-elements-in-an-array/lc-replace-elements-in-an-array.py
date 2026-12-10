class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        pos = {num:i for i, num in enumerate(nums)}

        for x,y in operations:
            ind = pos.pop(x)
            nums[ind] = y
            pos[y] = ind

        return nums