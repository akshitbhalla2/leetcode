# Last updated: 11/30/2026, 11:19:37 PM
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:

        # Approach 1: Tabulation (space optimized)
        # Time: O(m * n)
        # Space: O(min(m, n))
        rows, cols = max(m, n), min(m, n)
        dp = [1] * cols

        for r in range(1, rows):
            for c in range(1, cols):
                dp[c] += dp[c - 1]

        return dp[-1]

        # # Approach 2: Memoization
        # # Time: O(m * n)
        # # Space: O(m * n) for the memo, plus O(m + n) recursion stack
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

        # # Approach 3: Binomial coefficient
        # # Time: O(k) arithmetic operations, where k = min(m - 1, n - 1)
        # # Space: O(1) auxiliary integers, excluding big-integer bit storage
        # total_moves = m + n - 2
        # k = min(m - 1, n - 1)
        # paths = 1
        #
        # for i in range(1, k + 1):
        #     paths = paths * (total_moves - k + i) // i
        #
        # return paths

        # # One-line equivalent to Approach 3:
        # from math import comb
        # return comb(m + n - 2, m - 1)
