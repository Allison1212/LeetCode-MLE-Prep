class Solution:
    def minDistance(self, word1: str, word2: str) -> int:


        dp =[[float('inf') for _ in range(len(word2)+1) ]for _ in range(len(word1) + 1)]
        dp[len(word1)] = [len(word2)-i for i in range(len(word2)+1)]
        for i in range(len(word1)+1):
            dp[i][-1] = len(word1) -i 

        for i in range(len(word1)-1,-1,-1):
            for j in range(len(word2)-1,-1,-1):
                if i < len(word1) and j < len(word2) and word1[i] == word2[j]:
                    dp[i][j] = dp[i+1][j+1]
                else:
                    dp[i][j] = 1 + min(dp[i][j+1],dp[i+1][j],dp[i+1][j+1])
        
        return dp[0][0]

        # 这里思考主要从base case开始，如果一个string empty怎么办
        # 然后考虑3中变化的direction
        # initial dp长什么样考虑清楚
        # 遍历 边界和方向
