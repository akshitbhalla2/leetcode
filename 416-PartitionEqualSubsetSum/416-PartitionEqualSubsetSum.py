# Last updated: 12/16/2026, 9:57:35 PM
class Solution:
    def canPartition(self, nums: list[int]) -> bool:

        # # Approach 1: Memoization
        # # Time: O(n * target)
        # # Space: O(n * target) for the memo, plus O(n) recursion stack
        # total = sum(nums)

        # if total % 2:
        #     return False

        # target = total // 2

        # memo = {}

        # def dfs(i, remaining):

        #     if i == len(nums):
        #         return remaining == 0

        #     if (i, remaining) in memo:
        #         return memo[(i, remaining)]

        #     memo[(i, remaining)] = dfs(i + 1, remaining - nums[i]) or dfs(i + 1, remaining)

        #     return memo[(i, remaining)]

        # return dfs(0, target)

        # Approach 2: Tabulation (space optimized)
        total = sum(nums)

        if total % 2:
            return False

        target = total // 2
        # Time: O(n * target)
        # Space: O(target)
        dp = [False] * (target + 1)
        dp[0] = True

        for num in nums:
            for s in range(target, num - 1, -1):
                dp[s] |= dp[s - num]

        return dp[target]
