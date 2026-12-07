class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:

        dp = [1]* len(nums)
        for n in range(len(nums)-2,-1,-1):
            # 这个注意for 的最后一位是exclude 的
            for l in range(n+1,len(nums)):
                if nums[n] < nums[l]:
                    dp[n] = max(dp[n],dp[l]+1)
        return max(dp)

        # time complexity: O(n^2)
        # Space complexity O(n)