# Last updated: 12/12/2026, 2:10:46 AM
class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:

        if len(s1) + len(s2) != len(s3):
            return False

        # # Approach 1: Memoization
        # # Time: O((m + 1) * (n + 1))
        # # Space: O((m + 1) * (n + 1)) for the memo, plus O(m + n) recursion stack
        # memo = {}

        # def dfs(i, j):
        #     if (i == len(s1)) and (j == len(s2)):
        #         return True

        #     if (i, j) in memo:
        #         return memo[(i, j)]

        #     k = i + j
        #     result = False

        #     if (i < len(s1)) and (s1[i] == s3[k]):
        #         result = dfs(i + 1, j)

        #     if (not result) and (j < len(s2)) and (s2[j] == s3[k]):
        #         result = dfs(i, j + 1)

        #     memo[(i, j)] = result

        #     return result

        # return dfs(0, 0)

        # Approach 2: Tabulation
        m, n = len(s1), len(s2)

        # Time: O((m + 1) * (n + 1))
        # Space: O((m + 1) * (n + 1))
        dp = [[False] * (n + 1) for _ in range(m + 1)]
        dp[m][n] = True

        for i in range(m, -1, -1):
            for j in range(n, -1, -1):
                if i == m and j == n:
                    continue

                k = i + j

                if i < m and s1[i] == s3[k] and dp[i + 1][j]:
                    dp[i][j] = True

                if j < n and s2[j] == s3[k] and dp[i][j + 1]:
                    dp[i][j] = True

        return dp[0][0]

        # # Approach 3: Tabulation (space optimized)
        # # Time: O((m + 1) * (n + 1))
        # # Space: O(min(m, n) + 1)
        # if len(s2) > len(s1):
        #     s1, s2 = s2, s1
        # m, n = len(s1), len(s2)
        # next_row = [False] * (n + 1)
        # next_row[n] = True
        #
        # for i in range(m, -1, -1):
        #     current = [False] * (n + 1)
        #
        #     for j in range(n, -1, -1):
        #         if i == m and j == n:
        #             current[j] = True
        #             continue
        #
        #         k = i + j
        #         if i < m and s1[i] == s3[k] and next_row[j]:
        #             current[j] = True
        #
        #         if j < n and s2[j] == s3[k] and current[j + 1]:
        #             current[j] = True
        #
        #     next_row = current
        #
        # return next_row[0]
