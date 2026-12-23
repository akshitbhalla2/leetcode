# Last updated: 12/11/2026, 1:47:06 AM
class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:

        # # Approach 1: Memoization
        # # Time: O(n^2)
        # # Space: O(n^2) for the memo, plus O(n) recursion stack
        # # Note: recursion depth can reach O(len(s)) and exceed Python's recursion limit.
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

        # Approach 2: Tabulation
        n = len(s)
        # Time: O(n^2)
        # Space: O(n^2)
        dp = [[0] * n for _ in range(n)]

        for i in range(n - 1, -1, -1):
            dp[i][i] = 1

            for j in range(i + 1, n):
                if s[i] == s[j]:
                    dp[i][j] = 2 + dp[i + 1][j - 1]
                else:
                    dp[i][j] = max(dp[i + 1][j], dp[i][j - 1])

        return dp[0][n - 1]

        # # Approach 3: Tabulation (space optimized)
        # # Time: O(n^2)
        # # Space: O(n)
        # n = len(s)
        # dp = [0] * n
        #
        # for i in range(n - 1, -1, -1):
        #     dp[i] = 1
        #     diagonal = 0
        #
        #     for j in range(i + 1, n):
        #         previous = dp[j]
        #         if s[i] == s[j]:
        #             dp[j] = diagonal + 2
        #         else:
        #             dp[j] = max(dp[j], dp[j - 1])
        #         diagonal = previous
        #
        # return dp[n - 1]
