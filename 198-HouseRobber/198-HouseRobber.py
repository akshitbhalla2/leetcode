# Last updated: 11/30/2026, 2:19:53 AM
class Solution:
    def rob(self, nums: list[int]) -> int:

        # Approach 1: Tabulation (space optimized)
        # Time: O(n)
        # Space: O(1)
        previous = current = 0
        for amount in nums:
            previous, current = current, max(current, previous + amount)

        return current

        # # Approach 2: Memoization
        # # Time: O(n)
        # # Space: O(n) for the memo and recursion stack
        # memo = {}

        # def dfs(i):
        #     if i >= len(nums):
        #         return 0
        #     if i not in memo:
        #         memo[i] = max(nums[i] + dfs(i + 2), dfs(i + 1))
        #     return memo[i]

        # return dfs(0)

