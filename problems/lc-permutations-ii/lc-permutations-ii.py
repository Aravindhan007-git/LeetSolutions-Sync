class Solution:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:
        res = []
        def per(l,path):
            if len(l) == 0:
                res.append(path)
                return
            for i in range(len(l)):
                per(l[:i]+l[i+1:],path+[l[i]])
        per(nums,[])
        ans = []
        for v in res:
            if v not in ans:
                ans.append(v)

        return ans
