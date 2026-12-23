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

        # # Tabulation (space optimized)
        # # Observations:
        # # If characters match, extend the LCS of the previous prefixes by 1.
        # # Otherwise, skip one character from either string and take the larger LCS.
        # # dp[j] stores the LCS length for the processed text1 prefix and text2[:j].
        # # During an update, dp[j] is from the previous row, dp[j - 1] is from the current row,
        # # and previous_diagonal stores the previous row's dp[j - 1].

        # Tabulation (space optimized): O(mn) time, O(min(m, n)) space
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

        # # Hirschberg's algorithm:
        # # O(mn) time and O(min(m, n)) DP space
        # if len(text2) > len(text1):
        #     text1, text2 = text2, text1
        #
        # def lcs_row(a_start, a_end, b_start, b_end, reverse=False):
        #     width = b_end - b_start
        #     dp = [0] * (width + 1)
        #     indices = range(a_end - 1, a_start - 1, -1) if reverse else range(a_start, a_end)
        #
        #     for i in indices:
        #         previous_diagonal = 0
        #         for j in range(1, width + 1):
        #             b_index = b_end - j if reverse else b_start + j - 1
        #             previous_row = dp[j]
        #
        #             if text1[i] == text2[b_index]:
        #                 dp[j] = previous_diagonal + 1
        #             else:
        #                 dp[j] = max(dp[j], dp[j - 1])
        #
        #             previous_diagonal = previous_row
        #
        #     return dp
        #
        # def hirschberg(a_start, a_end, b_start, b_end):
        #     if a_start == a_end or b_start == b_end:
        #         return ""
        #
        #     if a_end - a_start == 1:
        #         for j in range(b_start, b_end):
        #             if text1[a_start] == text2[j]:
        #                 return text1[a_start]
        #         return ""
        #
        #     a_mid = (a_start + a_end) // 2
        #     left = lcs_row(a_start, a_mid, b_start, b_end)
        #     right = lcs_row(a_mid, a_end, b_start, b_end, reverse=True)
        #     width = b_end - b_start
        #     split_offset = max(range(width + 1), key=lambda j: left[j] + right[width - j])
        #     b_mid = b_start + split_offset
        #     del left, right
        #
        #     return (
        #         hirschberg(a_start, a_mid, b_start, b_mid)
        #         + hirschberg(a_mid, a_end, b_mid, b_end)
        #     )
        #
        # return hirschberg(0, len(text1), 0, len(text2))
