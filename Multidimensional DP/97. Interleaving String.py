class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        if len(s1) + len(s2) != len(s3):
            return False
        dp = [[False for _ in range(len(s2)+1)] for _ in range(len(s1)+1)]

        dp[len(s1)][len(s2)] = True

        for i in range(len(s1),-1,-1):
            for j in range(len(s2),-1,-1):
                if i < len(s1) and s1[i] == s3[i+j] and dp[i+1][j]:
                    dp[i][j] = True
                if j < len(s2) and s2[j] == s3[i+j] and dp[i][j+1]:
                    dp[i][j] = True
        
        return dp[0][0]


        # 我这里没想到的有3 个点
        # 1. 我没想到s3 的index = s1 的index + s2的index s1[i] == s3[i+j]
        # 2. 我没想到3个string 交叉可以转换成metrics （2 dimension 的dp）
        # 3. 我后面implement错的点是，我没想清楚如果如果是从s1取往s1方向的要true，s2 同理