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

        # # Approach 1: Memoization
        # # Time: O(n log n), using binary search for each of the three pass lengths
        # # Space: O(n) for the memo and recursion stack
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

        # Approach 2: Tabulation (space optimized)
        dp = [0] * (len(days) + 1)

        # Time: O(n log n)
        # Space: O(n)
        for i in range(len(days) - 1, -1, -1):
            dp[i] = float('inf')

            for duration, cost in zip([1, 7, 30], costs):
                j = bisect_left(days, days[i] + duration, i)
                dp[i] = min(dp[i], cost + dp[j])

        return dp[0]

        # # Approach 3: Tabulation with monotone pointers
        # # Time: O(n)
        # # Space: O(n) for dp; O(1) auxiliary pointers
        # n = len(days)
        # dp = [0] * (n + 1)
        # durations = [1, 7, 30]
        # next_day = [n] * len(durations)
        #
        # for i in range(n - 1, -1, -1):
        #     dp[i] = float('inf')
        #
        #     for p, (duration, cost) in enumerate(zip(durations, costs)):
        #         threshold = days[i] + duration
        #         while next_day[p] > i and days[next_day[p] - 1] >= threshold:
        #             next_day[p] -= 1
        #
        #         dp[i] = min(dp[i], cost + dp[next_day[p]])
        #
        # return dp[0]
