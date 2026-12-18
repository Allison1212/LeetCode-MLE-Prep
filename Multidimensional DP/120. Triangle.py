class Solution:
    def minimumTotal(self, triangle: list[list[int]]) -> int:

        dp = [0] * (len(triangle[-1])+1)

        for row in triangle[::-1]:
            for i, n in enumerate(row):
                dp[i] = n + min(dp[i],dp[i+1])
        
        return dp[0]

        # # Backtracking
        # self.min_path = float('inf')

        # def dfs(path,row,i):
        #     if len(path) == len(triangle):
        #         self.min_path = min(self.min_path, sum(path.copy()))
        #         return
        #     if row+1 < len(triangle):
        #         path.append(triangle[row+1][i])
        #         dfs(path,row+1,i)
        #         path.pop()
        #         if i+1 < len(triangle[row+1]):
        #             path.append(triangle[row+1][i+1])
        #             dfs(path,row+1,i+1)
        #             path.pop()
        
        # dfs([triangle[0][0]],0,0)
        # return self.min_path
