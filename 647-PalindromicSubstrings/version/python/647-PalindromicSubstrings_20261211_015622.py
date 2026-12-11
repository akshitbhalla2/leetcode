# Last updated: 12/11/2026, 1:56:22 AM
1class Solution:
2    def countSubstrings(self, s: str) -> int:
3
4        # count = 0
5
6        # def expand(l, r):
7        #     c = 0
8        #     while (l >= 0) and (r < len(s)) and (s[l] == s[r]):
9        #         c += 1
10        #         l -= 1
11        #         r += 1
12
13        #     return c
14
15        # for i in range(len(s)):
16        #     odd = expand(i, i)
17        #     even = expand(i, i + 1)
18
19        #     count += odd + even
20
21        # return count
22
23
24        # # Manacher's Algorithm: O(n)
25
26        # t = "^#" + "#".join(s) + "#$"
27        # p = [0] * len(t)
28
29        # center = right = 0
30        # count = 0
31
32        # for i in range(1, len(t) - 1):
33        #     mirror = 2 * center - i
34
35        #     if i < right:
36        #         p[i] = min(right - i, p[mirror])
37
38        #     while t[i + p[i] + 1] == t[i - p[i] - 1]:
39        #         p[i] += 1
40
41        #     if i + p[i] > right:
42        #         center = i
43        #         right = i + p[i]
44
45        #     count += (p[i] + 1) // 2
46
47        # return count
48
49        # Dynamic Programming: O(n^2)
50        n = len(s)
51        dp = [[False] * n for _ in range(n)]
52        count = 0
53
54        for i in range(n-1, -1, -1):
55            for j in range(i, n):
56                if s[i] == s[j] and (j-i <= 2 or dp[i+1][j-1]):
57                    dp[i][j] = True
58                    count += 1
59
60        return count