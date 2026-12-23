# Last updated: 12/18/2026, 2:07:38 AM
class Solution:
    def change(self, amount: int, coins: list[int]) -> int:

        # # Approach 1: Memoization
        # # Time: O(c * (amount + 1)), where c is the number of coin denominations
        # # Space: O(c * (amount + 1)) for the memo, plus O(amount + c) recursion stack
        # # Note: recursion depth can reach O(amount) and exceed Python's recursion limit.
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

        # Approach 2: Tabulation (space optimized)
        # Time: O(c * (amount + 1))
        # Space: O(amount + 1)
        dp = [0] * (amount + 1)
        dp[0] = 1

        for coin in coins:
            for s in range(coin, amount + 1):
                dp[s] += dp[s - coin]

        return dp[amount]
