# Last updated: 12/16/2026, 10:00:32 PM
class Solution:
    def findTargetSumWays(self, nums: list[int], target: int) -> int:

        # # Memoization
        # total = sum(nums)

        # if abs(target) > total or (total + target) % 2:
        #     return 0

        # goal = (total + target) // 2

        # memo = {}

        # def dfs(i, remaining):
        #
        #     if i == len(nums):
        #         return 1 if remaining == 0 else 0

        #     if (i, remaining) in memo:
        #         return memo[(i, remaining)]

        #     memo[(i, remaining)] = dfs(i + 1, remaining - nums[i]) + dfs(i + 1, remaining)

        #     return memo[(i, remaining)]

        # return dfs(0, goal)

        # Tabulation (space optimized)
        total = sum(nums)

        if abs(target) > total or (total + target) % 2:
            return 0

        goal = (total + target) // 2

        dp = [0] * (goal + 1)
        dp[0] = 1

        for n in nums:
            for s in range(goal, n - 1, -1):
                dp[s] += dp[s - n]

        return dp[goal]
