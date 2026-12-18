class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
        rows,cols = len(obstacleGrid)+1,len(obstacleGrid[0])+1

        dp = [[0 for _ in range(cols)] for _ in range(rows)]

        for r in range(1,rows):
            for c in range(1,cols):
                if (obstacleGrid[r-1][c-1] == 1): 
                    continue
                if r == c == 1:
                    dp[r][c] = 1
                else:
                    dp[r][c] = dp[r][c-1] + dp[r-1][c]
        return dp[rows-1][cols-1]
