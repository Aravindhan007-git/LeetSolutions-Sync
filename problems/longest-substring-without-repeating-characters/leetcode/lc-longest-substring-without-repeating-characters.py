class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        if not s:
            return 0
        l = []
        c = 0
        ma = 0
        s = list(s)
        
        dp = [0] * n
        dp[0] = 1
        l.append(s[0])
        for i in range(1,n):
            if s[i] not in l:
                dp[i] = dp[i-1]+1
                l.append(s[i])
            else:
                while s[i] in l:
                    l.pop(0)
                l.append(s[i])
                dp[i] = len(l)

        return max(dp)