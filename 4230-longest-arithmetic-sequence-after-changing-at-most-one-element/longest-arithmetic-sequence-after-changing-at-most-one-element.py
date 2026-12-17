class Solution:
    def longestArithmetic(self, nums: list[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n
        left = [2] * n
        left[0] = 1
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1
        right = [2] * n
        right[-1] = 1
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1
        ans = max(right[1] + 1, left[-2] + 1)
        for i in range(1, n - 1):
            ans = max(ans, left[i - 1] + 1, right[i + 1] + 1)
            if (nums[i + 1] - nums[i - 1]) % 2 == 0:
                diff = (nums[i + 1] - nums[i - 1]) // 2
                cur = 3
                if i >= 2 and nums[i - 1] - nums[i - 2] == diff:
                    cur += left[i - 1] - 1
                if i + 2 < n and nums[i + 2] - nums[i + 1] == diff:
                    cur += right[i + 1] - 1
                ans = max(ans, cur)
        return ans