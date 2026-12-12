# Last updated: 12/11/2026, 9:46:00 PM
1class Solution:
2    def numDistinct(self, s: str, t: str) -> int:
3
4        memo = {}
5
6        def dfs(i, j):
7
8            if j == len(t):
9                return 1
10
11            if i == len(s):
12                return 0
13
14            if (i, j) in memo:
15                return memo[(i, j)]
16
17            if s[i] == t[j]:
18                memo[(i, j)] = dfs(i + 1, j + 1) + dfs(i + 1, j)
19            else:
20                memo[(i, j)] = dfs(i + 1, j)
21            
22            return memo[(i, j)]
23
24        return dfs(0, 0)
25
26        
27        