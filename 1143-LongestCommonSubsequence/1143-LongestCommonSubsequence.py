# Last updated: 12/2/2026, 12:31:58 AM
class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:

        # # Approach 1: Memoization
        # # Time: O(m * n)
        # # Space: O(m * n) for the memo, plus O(m + n) recursion stack
        # # Note: recursion depth can reach O(len(text1) + len(text2)) and exceed Python's recursion limit.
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
        #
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
        #
        # print(seq)
        #
        # return length

        # # Approach 2: Tabulation (space optimized)
        # # Observations:
        # # If characters match, extend the LCS of the previous prefixes by 1.
        # # Otherwise, skip one character from either string and take the larger LCS.
        # # dp[j] stores the LCS length for the processed text1 prefix and text2[:j].
        # # During an update, dp[j] is from the previous row, dp[j - 1] is from the current row,
        # # and previous_diagonal stores the previous row's dp[j - 1].

        # Time: O(m * n)
        # Space: O(min(m, n))
        if len(text2) > len(text1):
            text1, text2 = text2, text1

        dp = [0] * (len(text2) + 1)

        for char1 in text1:
            previous_diagonal = 0

            for j, char2 in enumerate(text2, 1):
                previous_row = dp[j]

                if char1 == char2:
                    dp[j] = previous_diagonal + 1
                else:
                    dp[j] = max(dp[j], dp[j - 1])

                previous_diagonal = previous_row

        return dp[-1]

        # # Approach 3: Hirschberg's algorithm for LCS reconstruction (not implemented)
        # # Time: O(m * n)
        # # Space: O(min(m, n)) DP workspace, O(log(max(m, n) + 1)) recursion stack,
        # # and O(min(m, n)) for the reconstructed LCS
