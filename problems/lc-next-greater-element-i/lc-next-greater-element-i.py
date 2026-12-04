class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        l1 = len(nums1)
        l2 = len(nums2)
        res = []
        i = 0
        while i<l1:
            x = nums2.index(nums1[i])
            f = False
            for j in range(x,l2):
                if nums2[j]>nums1[i]:
                    res.append(nums2[j])
                    f = True
                    break
            if not f:
                res.append(-1)
            i+=1
        return res