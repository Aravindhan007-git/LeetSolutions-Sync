class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
        r = len(obstacleGrid)
        c = len(obstacleGrid[0])
        dp = [[0]*(c+1) for _ in range(r+1)]
        if obstacleGrid[0][0] != 1:
            dp[1][1] = 1
        for i in range(1,r+1):
            for j in range(1,c+1):
                if i == 1 and j == 1:
                    continue
                else:
                    if obstacleGrid[i-1][j-1] != 1:
                        dp[i][j] = dp[i-1][j] + dp[i][j-1]

        return dp[r][c]