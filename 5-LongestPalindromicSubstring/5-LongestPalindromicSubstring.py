# Last updated: 12/11/2026, 1:30:07 AM
class Solution:
    def longestPalindrome(self, s: str) -> str:

        result = ""

        def expand(l, r):
            while (l >= 0) and (r < len(s)) and (s[l] == s[r]):
                l -= 1
                r += 1

            return s[l + 1: r]

        for i in range(len(s)):
            odd = expand(i, i)
            even = expand(i, i + 1)

            result = max(result, odd, even, key=len)

        return result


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

