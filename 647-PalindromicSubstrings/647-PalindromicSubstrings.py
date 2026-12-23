# Last updated: 12/11/2026, 1:56:22 AM
class Solution:
    def countSubstrings(self, s: str) -> int:

        # Approach 1: Expand around each possible center
        # Time: O(n^2)
        # Space: O(1)
        count = 0

        def expand(l, r):
            c = 0
            while (l >= 0) and (r < len(s)) and (s[l] == s[r]):
                c += 1
                l -= 1
                r += 1

            return c

        for i in range(len(s)):
            odd = expand(i, i)
            even = expand(i, i + 1)

            count += odd + even

        return count


        # # Approach 2: Manacher's algorithm
        # # Time: O(n)
        # # Space: O(n)

        # t = "^#" + "#".join(s) + "#$"
        # p = [0] * len(t)

        # center = right = 0
        # count = 0

        # for i in range(1, len(t) - 1):
        #     mirror = 2 * center - i

        #     if i < right:
        #         p[i] = min(right - i, p[mirror])

        #     while t[i + p[i] + 1] == t[i - p[i] - 1]:
        #         p[i] += 1

        #     if i + p[i] > right:
        #         center = i
        #         right = i + p[i]

        #     count += (p[i] + 1) // 2

        # return count

        # # Approach 3: Tabulation
        # # Time: O(n^2)
        # # Space: O(n^2)
        # n = len(s)
        # dp = [[False] * n for _ in range(n)]
        # count = 0
        #
        # for i in range(n-1, -1, -1):
        #     for j in range(i, n):
        #         if s[i] == s[j] and (j-i <= 2 or dp[i+1][j-1]):
        #             dp[i][j] = True
        #             count += 1
        #
        # return count

        # # Approach 4: Memoization
        # # Time: O(n^2)
        # # Space: O(n^2) for the memo, plus O(n) recursion stack
        # memo = {}

        # def is_palindrome(i, j):
        #     if i >= j:
        #         return True
        #     if (i, j) not in memo:
        #         memo[(i, j)] = s[i] == s[j] and is_palindrome(i + 1, j - 1)
        #     return memo[(i, j)]

        # n = len(s)
        # return sum(
        #     is_palindrome(i, j)
        #     for i in range(n)
        #     for j in range(i, n)
        # )