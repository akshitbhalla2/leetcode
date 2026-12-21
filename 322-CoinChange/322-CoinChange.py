# Last updated: 12/18/2026, 1:53:50 AM
class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:

        # # Memoization
        # memo = {}

        # def dfs(i, remaining):
        #     if remaining == 0:
        #         return 0

        #     if i == len(coins) or remaining < 0:
        #         return float('inf')

        #     if (i, remaining) in memo:
        #         return memo[(i, remaining)]

        #     # Include: stay at i because coins can be reused
        #     # Exclude: move to the next coin
        #     memo[(i, remaining)] = min(
        #         1 + dfs(i, remaining - coins[i]),
        #         dfs(i + 1, remaining)
        #     )

        #     return memo[(i, remaining)]

        # result = dfs(0, amount)
        # return result if result != float('inf') else -1

        # Tabulation (space optimized)
        dp = [float('inf')] * (amount + 1)
        dp[0] = 0

        for coin in coins:
            for s in range(coin, amount + 1):
                dp[s] = min(dp[s], 1 + dp[s - coin])

        return dp[amount] if dp[amount] != float('inf') else -1
