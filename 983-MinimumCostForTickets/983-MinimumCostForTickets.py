# Last updated: 12/18/2026, 1:57:49 AM
# from bisect import bisect_left

def bisect_left(nums, target, lo=0):
    left, right = lo, len(nums)

    while left < right:
        mid = (left + right) // 2

        if nums[mid] < target:
            left = mid + 1
        else:
            right = mid

    return left


class Solution:
    def mincostTickets(self, days: list[int], costs: list[int]) -> int:

        # # Memoization
        # memo = {}

        # def dfs(i):
        #     if i == len(days):
        #         return 0

        #     if i in memo:
        #         return memo[i]

        #     memo[i] = float('inf')

        #     for duration, cost in zip([1, 7, 30], costs):
        #         j = bisect_left(days, days[i] + duration, i)
        #         memo[i] = min(memo[i], cost + dfs(j))

        #     return memo[i]

        # return dfs(0)

        # Tabulation (space optimized)
        dp = [0] * (len(days) + 1)

        for i in range(len(days) - 1, -1, -1):
            dp[i] = float('inf')

            for duration, cost in zip([1, 7, 30], costs):
                j = bisect_left(days, days[i] + duration, i)
                dp[i] = min(dp[i], cost + dp[j])

        return dp[0]
