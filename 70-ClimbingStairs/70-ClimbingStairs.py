# Last updated: 11/16/2026, 12:02:39 AM
class Solution:
    def climbStairs(self, n: int) -> int:

        # Tabulation (space optimized): O(n) time, O(1) space
        prev, curr = 1, 1
        for _ in range(n - 1):
            prev, curr = curr, prev + curr
        return curr

        # Memoization:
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
