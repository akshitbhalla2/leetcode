# Last updated: 12/18/2026, 1:53:50 AM
1class Solution:
2    def coinChange(self, coins: list[int], amount: int) -> int:
3
4        # Memoization
5        memo = {}
6
7        def dfs(i, remaining):
8            if remaining == 0:
9                return 0
10
11            if i == len(coins) or remaining < 0:
12                return float('inf')
13
14            if (i, remaining) in memo:
15                return memo[(i, remaining)]
16
17            # Include: stay at i because coins can be reused
18            # Exclude: move to the next coin
19            memo[(i, remaining)] = min(
20                1 + dfs(i, remaining - coins[i]),
21                dfs(i + 1, remaining)
22            )
23
24            return memo[(i, remaining)]
25
26        result = dfs(0, amount)
27        return result if result != float('inf') else -1
28        