# Last updated: 12/12/2026, 2:23:50 AM
class Solution:
    def shortestCommonSupersequence(self, str1: str, str2: str) -> str:

        # # Approach 1: Memoization
        # # Time: O(m * n * (m + n)) due to constructing strings for each state
        # # Space: O(m * n * (m + n)) for memoized strings, plus O(m + n) recursion stack
        # # Note: recursion depth can reach O(len(str1) + len(str2)) and exceed Python's recursion limit.
        # memo = {}

        # def dfs(i, j):
        #     if i == len(str1):
        #         return str2[j:]

        #     if j == len(str2):
        #         return str1[i:]

        #     if (i, j) in memo:
        #         return memo[(i, j)]

        #     if str1[i] == str2[j]:
        #         memo[(i, j)] = str1[i] + dfs(i + 1, j + 1)
        #     else:
        #         memo[(i, j)] = min(
        #             str1[i] + dfs(i + 1, j),
        #             str2[j] + dfs(i, j + 1),
        #             key=len,
        #         )

        #     return memo[(i, j)]

        # return dfs(0, 0)

        # Approach 2: Tabulation
        m, n = len(str1), len(str2)
        # Time: O(m * n)
        # Space: O(m * n), including the DP table
        dp = [[0] * (n + 1) for _ in range(m + 1)]

        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1, -1):
                if str1[i] == str2[j]:
                    dp[i][j] = 1 + dp[i + 1][j + 1]
                else:
                    dp[i][j] = max(dp[i + 1][j], dp[i][j + 1])

        result = []
        i = j = 0

        while i < m and j < n:
            if str1[i] == str2[j]:
                result.append(str1[i])
                i += 1
                j += 1
            elif dp[i + 1][j] >= dp[i][j + 1]:
                result.append(str1[i])
                i += 1
            else:
                result.append(str2[j])
                j += 1

        result.extend(str1[i:])
        result.extend(str2[j:])

        return "".join(result)

        # # Approach 3: Hirschberg's algorithm for SCS reconstruction (not implemented)
        # # Time: O(m * n)
        # # Space: O(min(m, n)) DP workspace, O(log(max(m, n) + 1)) recursion stack,
        # # and O(m + n) for the LCS and SCS output
