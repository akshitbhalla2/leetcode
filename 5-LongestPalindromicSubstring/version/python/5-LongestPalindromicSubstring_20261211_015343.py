# Last updated: 12/11/2026, 1:53:43 AM
1class Solution:
2    def longestPalindrome(self, s: str) -> str:
3
4        # result = ""
5
6        # def expand(l, r):
7        #     while (l >= 0) and (r < len(s)) and (s[l] == s[r]):
8        #         l -= 1
9        #         r += 1
10
11        #     return s[l + 1: r] 
12
13        # for i in range(len(s)):
14        #     odd = expand(i, i)
15        #     even = expand(i, i + 1)
16
17        #     result = max(result, odd, even, key=len)
18
19        # return result
20
21
22        # # Manacher's Algorithm: O(n)
23
24        # t = "^#" + "#".join(s) + "#$"
25        # p = [0] * len(t)
26
27        # center = right = 0
28
29        # for i in range(1, len(t) - 1):
30        #     mirror = 2 * center - i
31
32        #     if i < right:
33        #         p[i] = min(right - i, p[mirror])
34
35        #     while t[i + p[i] + 1] == t[i - p[i] - 1]:
36        #         p[i] += 1
37
38        #     if i + p[i] > right:
39        #         center = i
40        #         right = i + p[i]
41
42        # max_len = max(p)
43        # center = p.index(max_len)
44
45        # start = (center - max_len) // 2
46        # return s[start:start + max_len]
47
48        # Dynamic Programming: O(n^2)
49        n = len(s)
50        dp = [[False] * n for _ in range(n)]
51        start, max_len = 0, 1
52
53        for i in range(n-1, -1, -1):
54            for j in range(i, n):
55                if s[i] == s[j] and (j-i <= 2 or dp[i+1][j-1]):
56                    dp[i][j] = True
57
58                    if j-i+1 > max_len:
59                        start, max_len = i, j-i+1
60
61        return s[start:start+max_len]
62        