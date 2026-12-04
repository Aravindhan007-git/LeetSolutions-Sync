class Solution:
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        r = len(matrix)
        c = len(matrix[0])
        dp = [[0]*(c) for _ in range(r)]
        dp[0] = matrix[0]
        for i in range(1,r):
            for j in range(c):
                x = []
                if j>0:
                    x.append(dp[i-1][j-1])
                x.append(dp[i-1][j])
                if j<c-1:
                    x.append(dp[i-1][j+1])
                dp[i][j] = matrix[i][j]+min(x)

        return min(dp[-1])