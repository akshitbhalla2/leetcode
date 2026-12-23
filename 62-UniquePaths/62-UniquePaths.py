# Last updated: 11/30/2026, 11:19:37 PM
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:

        # Tabulation (space optimized): O(mn) time, O(min(m, n)) space
        rows, cols = max(m, n), min(m, n)
        dp = [1] * cols

        for r in range(1, rows):
            for c in range(1, cols):
                dp[c] += dp[c - 1]

        return dp[-1]

        # Memoization:
        # memo = {}

        # def dfs(r, c):
        #     if r >= m or c >= n:
        #         return 0
        #     if r == m - 1 and c == n - 1:
        #         return 1
        #     if (r, c) not in memo:
        #         memo[(r, c)] = dfs(r + 1, c) + dfs(r, c + 1)
        #     return memo[(r, c)]

        # return dfs(0, 0)

