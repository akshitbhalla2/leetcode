# Last updated: 12/11/2026, 1:30:07 AM
1class Solution:
2    def longestPalindrome(self, s: str) -> str:
3
4        result = ""
5
6        def expand(l, r):
7            while (l >= 0) and (r < len(s)) and (s[l] == s[r]):
8                l -= 1
9                r += 1
10
11            return s[l + 1: r] 
12
13        for i in range(len(s)):
14            odd = expand(i, i)
15            even = expand(i, i + 1)
16
17            result = max(result, odd, even, key=len)
18
19        return result
20        