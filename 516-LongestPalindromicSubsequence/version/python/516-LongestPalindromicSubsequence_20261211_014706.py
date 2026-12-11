# Last updated: 12/11/2026, 1:47:06 AM
1class Solution:
2    def longestPalindromeSubseq(self, s: str) -> int:
3
4        memo = {}
5
6        def dfs(i, j):
7            if i > j:
8                return 0
9            
10            if i == j:
11                return 1
12
13            if (i, j) in memo:
14                return memo[(i, j)]
15            
16            if s[i] == s[j]:
17                memo[(i, j)] = 2 + dfs(i + 1, j - 1)
18            else:
19                memo[(i, j)] = max(dfs(i + 1, j), dfs(i, j - 1))
20
21            return memo[(i, j)]
22
23        return dfs(0, len(s) - 1)
24
25        