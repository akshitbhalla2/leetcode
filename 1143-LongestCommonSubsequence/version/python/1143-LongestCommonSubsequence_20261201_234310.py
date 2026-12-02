# Last updated: 12/1/2026, 11:43:10 PM
1from functools import cache
2
3class Solution:
4    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
5
6        @cache
7        def dfs(i, j):
8            if i == len(text1) or j == len(text2):
9                return 0
10
11            if text1[i] == text2[j]:
12                return 1 + dfs(i + 1, j + 1)
13
14            return max(dfs(i + 1, j), dfs(i, j + 1))
15
16        return dfs(0, 0)
17
18
19        # m = len(text1)
20        # n = len(text2)
21
22        # dp = [[0 for _ in range(n + 1)] for _ in range(m + 1)]
23
24        # for i in range(m):
25        #     for j in range(n):
26        #         if text1[i] == text2[j]:
27        #             dp[i + 1][j + 1] = 1 + dp[i][j]
28        #         else:
29        #             dp[i + 1][j + 1] = max(dp[i][j + 1], dp[i + 1][j])
30
31        # return dp[m][n]
32        