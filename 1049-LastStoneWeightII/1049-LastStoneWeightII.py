# Last updated: 12/17/2026, 12:04:00 AM
class Solution:
    def lastStoneWeightII(self, stones: list[int]) -> int:

        # # Approach 1: Memoization
        # # Time: O(n * (target + 1))
        # # Space: O(n * (target + 1)) for the memo, plus O(n) recursion stack
        # target = sum(stones) // 2

        # memo = {}

        # def dfs(i, remaining):
        #     if i == len(stones):
        #         return 0

        #     if (i, remaining) in memo:
        #         return memo[(i, remaining)]

        #     result = dfs(i + 1, remaining)

        #     if stones[i] <= remaining:
        #         result = max(
        #             result,
        #             stones[i] + dfs(i + 1, remaining - stones[i])
        #         )

        #     memo[(i, remaining)] = result
        #     return memo[(i, remaining)]

        # best = dfs(0, target)

        # return sum(stones) - 2 * best

        # Approach 2: Tabulation (space optimized)
        target = sum(stones) // 2

        # Time: O(n * (target + 1))
        # Space: O(target + 1)
        dp = [0] * (target + 1)

        for stone in stones:
            for s in range(target, stone - 1, -1):
                dp[s] = max(dp[s], stone + dp[s - stone])

        return sum(stones) - 2 * dp[target]
