# Last updated: 12/1/2026, 1:24:19 AM
1class Solution:
2    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
3
4        m = len(text1)
5        n = len(text2)
6
7        dp = [[0 for _ in range(n + 1)] for _ in range(m + 1)]
8
9        for i in range(m):
10            for j in range(n):
11                if text1[i] == text2[j]:
12                    dp[i + 1][j + 1] = 1 + dp[i][j]
13                else:
14                    dp[i + 1][j + 1] = max(dp[i][j + 1], dp[i + 1][j])
15
16        return dp[m][n]
17        