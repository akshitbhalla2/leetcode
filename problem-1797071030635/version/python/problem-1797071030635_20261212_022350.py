# Last updated: 12/12/2026, 2:23:50 AM
1class Solution:
2    def shortestCommonSupersequence(self, str1: str, str2: str) -> str:
3
4        # # Memoization
5        # memo = {}
6
7        # def dfs(i, j):
8        #     if i == len(str1):
9        #         return str2[j:]
10
11        #     if j == len(str2):
12        #         return str1[i:]
13
14        #     if (i, j) in memo:
15        #         return memo[(i, j)]
16
17        #     if str1[i] == str2[j]:
18        #         memo[(i, j)] = str1[i] + dfs(i + 1, j + 1)
19        #     else:
20        #         memo[(i, j)] = min(str1[i] + dfs(i + 1, j), str2[j] + dfs(i, j + 1), key=len)
21
22        #     return memo[(i, j)]
23
24        # return dfs(0, 0)
25
26        # Tabulation
27        m, n = len(str1), len(str2)
28        dp = [[0] * (n + 1) for _ in range(m + 1)]
29
30        for i in range(m - 1, -1, -1):
31            for j in range(n - 1, -1, -1):
32                if str1[i] == str2[j]:
33                    dp[i][j] = 1 + dp[i + 1][j + 1]
34                else:
35                    dp[i][j] = max(dp[i + 1][j], dp[i][j + 1])
36        
37        result = []
38        i = j = 0
39
40        while i < m and j < n:
41            if str1[i] == str2[j]:
42                result.append(str1[i])
43                i += 1
44                j += 1
45            elif dp[i + 1][j] >= dp[i][j + 1]:
46                result.append(str1[i])
47                i += 1
48            else:
49                result.append(str2[j])
50                j += 1
51
52        result.extend(str1[i:])
53        result.extend(str2[j:])
54
55        return "".join(result)