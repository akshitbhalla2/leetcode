# Last updated: 12/18/2026, 2:07:38 AM
1class Solution:
2    def change(self, amount: int, coins: list[int]) -> int:
3
4        # Memoization
5        memo = {}
6
7        def dfs(i, remaining):
8
9            if remaining == 0:
10                return 1
11                
12            if i == len(coins) or remaining < 0:
13                return 0
14
15            if (i, remaining) in memo:
16                return memo[(i, remaining)]
17
18            memo[(i, remaining)] = (
19                dfs(i, remaining - coins[i]) +  # include
20                dfs(i + 1, remaining)           # exclude
21            )
22            return memo[(i, remaining)]
23
24        return dfs(0, amount)
25        