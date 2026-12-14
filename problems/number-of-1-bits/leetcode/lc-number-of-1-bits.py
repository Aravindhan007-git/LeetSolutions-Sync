class Solution:
    def hammingWeight(self, n: int) -> int:
        s = list(bin(n)[2:])
        return s.count("1")