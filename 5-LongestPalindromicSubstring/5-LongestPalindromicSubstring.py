# Last updated: 12/11/2026, 1:53:43 AM
class Solution:
    def longestPalindrome(self, s: str) -> str:

        # result = ""

        # def expand(l, r):
        #     while (l >= 0) and (r < len(s)) and (s[l] == s[r]):
        #         l -= 1
        #         r += 1

        #     return s[l + 1: r]

        # for i in range(len(s)):
        #     odd = expand(i, i)
        #     even = expand(i, i + 1)

        #     result = max(result, odd, even, key=len)

        # return result


        # # Manacher's Algorithm: O(n)

        # t = "^#" + "#".join(s) + "#$"
        # p = [0] * len(t)

        # center = right = 0

        # for i in range(1, len(t) - 1):
        #     mirror = 2 * center - i

        #     if i < right:
        #         p[i] = min(right - i, p[mirror])

        #     while t[i + p[i] + 1] == t[i - p[i] - 1]:
        #         p[i] += 1

        #     if i + p[i] > right:
        #         center = i
        #         right = i + p[i]

        # max_len = max(p)
        # center = p.index(max_len)

        # start = (center - max_len) // 2
        # return s[start:start + max_len]

        # Tabulation (dynamic programming): O(n^2)
        n = len(s)
        dp = [[False] * n for _ in range(n)]
        start, max_len = 0, 1

        for i in range(n-1, -1, -1):
            for j in range(i, n):
                if s[i] == s[j] and (j-i <= 2 or dp[i+1][j-1]):
                    dp[i][j] = True

                    if j-i+1 > max_len:
                        start, max_len = i, j-i+1

        return s[start:start+max_len]

        # Memoization alternative (top-down DP):
        # memo = {}

        # def is_palindrome(i, j):
        #     if i >= j:
        #         return True
        #     if (i, j) not in memo:
        #         memo[(i, j)] = s[i] == s[j] and is_palindrome(i + 1, j - 1)
        #     return memo[(i, j)]

        # n = len(s)
        # start, max_len = 0, 0
        # for i in range(n):
        #     for j in range(i, n):
        #         if j - i + 1 > max_len and is_palindrome(i, j):
        #             start, max_len = i, j - i + 1
        # return s[start:start + max_len]

