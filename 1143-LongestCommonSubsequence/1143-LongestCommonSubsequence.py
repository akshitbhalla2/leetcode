# Last updated: 12/2/2026, 12:31:58 AM
class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:

        # # Memoization
        # memo = {}

        # def dfs(i, j):
        #     if i == len(text1) or j == len(text2):
        #         return 0

        #     if (i, j) in memo:
        #         return memo[(i, j)]

        #     if text1[i] == text2[j]:
        #         memo[(i, j)] = 1 + dfs(i + 1, j + 1)
        #     else:
        #         memo[(i, j)] = max(dfs(i + 1, j), dfs(i, j + 1))

        #     return memo[(i, j)]

        # length = dfs(0, 0)

        # # Reconstruct
        # seq = []
        # i = j = 0
        # while i < len(text1) and j < len(text2):
        #     if text1[i] == text2[j]:
        #         seq.append(text1[i])
        #         i += 1
        #         j += 1
        #     elif dfs(i + 1, j) >= dfs(i, j + 1):
        #         i += 1
        #     else:
        #         j += 1

        # print(seq)

        # return length

        # Tabulation
        # Observations:
        # If characters match, they contribute 1 unit to the LCS length.
        # If characters don't match, we can either skip the character from text1 or text2 and take the maximum LCS length from those two options.
        # Therefore, LCS(i, j) = 1 + LCS(i + 1, j + 1) if text1[i] == text2[j] else max(LCS(i + 1, j), LCS(i, j + 1))
        # Where base case is LCS(len(text1), j) = 0 and LCS(i, len(text2)) = 0 for any i and j.
        # So we can use dynamic programming to build a table of LCS lengths for all pairs of indices in text1 and text2.
        # And fill it from the bottom up, starting from the base cases and working our way up to the full strings.

        m = len(text1)
        n = len(text2)

        dp = [[0 for _ in range(n + 1)] for _ in range(m + 1)]

        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1, -1):
                if text1[i] == text2[j]:
                    dp[i][j] = 1 + dp[i + 1][j + 1]
                else:
                    dp[i][j] = max(dp[i][j + 1], dp[i + 1][j])

        # # Reconstruct
        # seq = []
        # i = j = 0
        # while i < len(text1) and j < len(text2):
        #     if text1[i] == text2[j]:
        #         seq.append(text1[i])
        #         i += 1
        #         j += 1
        #     elif dp[i + 1][j] >= dp[i][j + 1]:
        #         i += 1
        #     else:
        #         j += 1

        # print(seq)

        return dp[0][0]
