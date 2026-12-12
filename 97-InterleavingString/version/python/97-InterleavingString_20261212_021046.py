# Last updated: 12/12/2026, 2:10:46 AM
1class Solution:
2    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
3
4        if len(s1) + len(s2) != len(s3):
5            return False
6
7        # Memoization
8        memo = {}
9
10        def dfs(i, j):
11            if  (i == len(s1)) and (j == len(s2)):
12                return True
13
14            if (i, j) in memo:
15                return memo[(i, j)]
16
17            k = i + j
18            result = False
19
20            if (i < len(s1)) and (s1[i] == s3[k]):
21                result = dfs(i + 1, j)
22
23            if (not result) and (j < len(s2)) and (s2[j] == s3[k]):
24                result = dfs(i, j + 1)
25
26            memo[(i, j)] = result
27
28            return result
29
30        return dfs(0, 0) 