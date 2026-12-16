# Last updated: 12/11/2026, 1:47:06 AM
class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:

        # # Memoization
        # memo = {}

        # def dfs(i, j):
        #     if i > j:
        #         return 0

        #     if i == j:
        #         return 1

        #     if (i, j) in memo:
        #         return memo[(i, j)]

        #     if s[i] == s[j]:
        #         memo[(i, j)] = 2 + dfs(i + 1, j - 1)
        #     else:
        #         memo[(i, j)] = max(dfs(i + 1, j), dfs(i, j - 1))

        #     return memo[(i, j)]

        # return dfs(0, len(s) - 1)

        # Tabulation
        n = len(s)
        dp = [[0] * n for _ in range(n)]

        for i in range(n - 1, -1, -1):
            dp[i][i] = 1

            for j in range(i + 1, n):
                if s[i] == s[j]:
                    dp[i][j] = 2 + dp[i + 1][j - 1]
                else:
                    dp[i][j] = max(dp[i + 1][j], dp[i][j - 1])

        return dp[0][n - 1]
