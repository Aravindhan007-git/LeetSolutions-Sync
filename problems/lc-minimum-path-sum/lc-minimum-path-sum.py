class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        r = len(grid)
        c = len(grid[0])
        dp = [[0]*(c) for _ in range(r)]
        dp[0][0]= grid[0][0]
        for i in range(r):
            for j in range(c):
                if i == 0 and j == 0:
                    continue
                if i == 0:
                    dp[i][j] = dp[0][j-1] + grid[0][j]
                elif j == 0:
                    dp[i][j] = dp[i-1][0] + grid[i][0]
                else:
                    dp[i][j] = grid[i][j] + min(dp[i-1][j], dp[i][j-1])

        return dp[r-1][c-1]