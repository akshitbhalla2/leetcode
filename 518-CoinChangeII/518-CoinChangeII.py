# Last updated: 12/18/2026, 2:07:38 AM
class Solution:
    def change(self, amount: int, coins: list[int]) -> int:

        # # Memoization
        # memo = {}

        # def dfs(i, remaining):

        #     if remaining == 0:
        #         return 1

        #     if i == len(coins) or remaining < 0:
        #         return 0

        #     if (i, remaining) in memo:
        #         return memo[(i, remaining)]

        #     memo[(i, remaining)] = (
        #         dfs(i, remaining - coins[i]) +  # include
        #         dfs(i + 1, remaining)           # exclude
        #     )
        #     return memo[(i, remaining)]

        # return dfs(0, amount)

        # Tabulation (space optimized)
        dp = [0] * (amount + 1)
        dp[0] = 1

        for coin in coins:
            for s in range(coin, amount + 1):
                dp[s] += dp[s - coin]

        return dp[amount]
