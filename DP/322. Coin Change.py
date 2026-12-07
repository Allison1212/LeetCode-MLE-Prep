class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:


        # DP - bottom up
        # Calcaulte DP[0],DP[1],DP[2], DP[3], DP[4], DP[5], DP[6] then DP[7]. 
        #DP[7] will be min(DP[1]+DP[6], DP[3]+DP[4],DP[2]+DP[5])
        dp = [amount+1] * (amount+1)
        dp[0] = 0
        for a in range(1,amount+1):
            for c in coins:
                if a-c >=0:
                    dp[a] = min(dp[a], 1 + dp[a-c])
        
        return dp[amount] if dp[amount] != amount + 1 else -1
        # Time complexity: O(amount * len(coins))
        # Space complexity: O(amount+1)



        # # Brute force: backtracking
        # coins.sort(reverse=True)
        # path = []
        # self.min_count = float('inf')
        # def dp(amount):
        #     if amount == 0:
        #         self.min_count = min(self.min_count,len(path))
        #         return 

        #     for c in coins:
        #         if amount - c >= 0:
        #             path.append(c)
        #             dp(amount - c)
        #             path.pop()
        # dp(amount)
        # return self.min_count if self.min_count != float('inf') else -1