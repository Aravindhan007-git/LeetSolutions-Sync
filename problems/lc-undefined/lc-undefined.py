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

