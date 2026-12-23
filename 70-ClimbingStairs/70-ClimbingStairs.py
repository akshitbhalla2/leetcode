# Last updated: 11/16/2026, 12:02:39 AM
class Solution:
    def climbStairs(self, n: int) -> int:

        # # Approach 1: Memoization
        # # Time: O(n)
        # # Space: O(n) for the memo and recursion stack
        # memo = {}

        # def dfs(step):
        #     if step == n:
        #         return 1
        #     if step > n:
        #         return 0
        #     if step not in memo:
        #         memo[step] = dfs(step + 1) + dfs(step + 2)
        #     return memo[step]

        # return dfs(0)

        # Approach 2: Tabulation (space optimized)
        # Observations: ways(n) = ways(n - 1) + ways(n - 2), with ways(0) = ways(1) = 1.
        # Time: O(n)
        # Space: O(1)
        prev, curr = 1, 1
        for _ in range(n - 1):
            prev, curr = curr, prev + curr
        return curr
