class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        n = len(temperatures)
        dp = [0]*n
        stack = []
        for i in range(n):
            while stack and temperatures[i] > temperatures[stack[-1]]:
                v = stack.pop()
                dp[v] = i-v
            stack.append(i)
        return dp
             