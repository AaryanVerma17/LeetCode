class Solution:
    def minimumCost(self, nums: list[int], cost: list[int], k: int) -> int:
        n = len(nums)
        nums_sum = [0] * (n + 1)
        cost_sum = [0] * (n + 1)
        for i in range(n):
            nums_sum[i + 1] = nums_sum[i] + nums[i]
            cost_sum[i + 1] = cost_sum[i] + cost[i]
        dp = [10**18] * (n + 1)
        dp[0] = 0
        for end in range(1, n + 1):
            for start in range(end):
                current_cost = (
                    dp[start]
                    + nums_sum[end] * (cost_sum[end] - cost_sum[start])
                    + k * (cost_sum[n] - cost_sum[start])
                )
                dp[end] = min(dp[end], current_cost)
        return dp[n]