# Last updated: 12/16/2026, 10:43:56 PM
class Solution:
    def findMaxForm(self, strs: list[str], m: int, n: int) -> int:

        # # Approach 1: Memoization
        # # Time: O(S * (m + 1) * (n + 1) * L), where S is len(strs) and L is the max string length
        # # Space: O(S * (m + 1) * (n + 1)) for the memo, plus O(S) recursion stack
        # memo = {}

        # def dfs(i, zeros, ones):
        #     if i == len(strs):
        #         return 0

        #     if (i, zeros, ones) in memo:
        #         return memo[(i, zeros, ones)]

        #     z = strs[i].count('0')
        #     o = strs[i].count('1')

        #     # Exclude
        #     result = dfs(i + 1, zeros, ones)

        #     # Include, if within capacity
        #     if (z <= zeros) and (o <= ones):
        #         result = max(result, 1 + dfs(i + 1, zeros - z, ones - o))

        #     memo[(i, zeros, ones)] = result
        #     return result

        # return dfs(0, m, n)

        # Approach 2: Tabulation (space optimized)
        # Time: O(T + S * (m + 1) * (n + 1)), where T is the total input string length
        # Space: O((m + 1) * (n + 1))
        dp = [[0] * (n + 1) for _ in range(m + 1)]

        for s in strs:
            z = s.count('0')
            o = s.count('1')

            for zeros in range(m, z - 1, -1):
                for ones in range(n, o - 1, -1):
                    dp[zeros][ones] = max(dp[zeros][ones], 1 + dp[zeros - z][ones - o])

        return dp[m][n]
