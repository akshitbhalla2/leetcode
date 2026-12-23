# Last updated: 12/11/2026, 9:46:00 PM
class Solution:
    def numDistinct(self, s: str, t: str) -> int:

        # # Approach 1: Memoization
        # # Time: O(m * n)
        # # Space: O(m * n) for the memo, plus O(m) recursion stack
        # # Note: recursion depth can reach O(len(s)) and exceed Python's recursion limit.
        # memo = {}

        # def dfs(i, j):

        #     if j == len(t):
        #         return 1

        #     if i == len(s):
        #         return 0

        #     if (i, j) in memo:
        #         return memo[(i, j)]

        #     if s[i] == t[j]:
        #         memo[(i, j)] = dfs(i + 1, j + 1) + dfs(i + 1, j)
        #     else:
        #         memo[(i, j)] = dfs(i + 1, j)

        #     return memo[(i, j)]

        # return dfs(0, 0)

        # Approach 2: Tabulation
        m, n = len(s), len(t)
        # Time: O(m * n)
        # Space: O(m * n)
        dp = [[0] * (n + 1) for _ in range(m + 1)]

        for i in range(m + 1):
            dp[i][n] = 1

        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1, -1):
                if s[i] == t[j]:
                    dp[i][j] = dp[i + 1][j + 1] + dp[i + 1][j]
                else:
                    dp[i][j] = dp[i + 1][j]

        return dp[0][0]

        # # Approach 3: Tabulation (space optimized)
        # # Time: O((m + 1) * (n + 1))
        # # Space: O(min(m, n) + 1)
        # m, n = len(s), len(t)
        # if n > m:
        #     return 0
        #
        # dp = [0] * (n + 1)
        # dp[0] = 1
        #
        # for char in s:
        #     for j in range(n - 1, -1, -1):
        #         if char == t[j]:
        #             dp[j + 1] += dp[j]
        #
        # return dp[n]
