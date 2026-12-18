class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        rows, cols = len(grid)+1,len(grid[0])+1
        default_value = float('inf')
        dp = [[default_value for _ in range(cols)] for _ in range(rows) ]
        

        for i in range(1,rows):
            for j in range(1,cols):
                if i == 1 and j == 1:
                    dp[i][j] = grid[0][0]
                else:
                    dp[i][j] = grid[i-1][j-1] + min(dp[i-1][j],dp[i][j-1])
        
        return dp[rows-1][cols-1]
        