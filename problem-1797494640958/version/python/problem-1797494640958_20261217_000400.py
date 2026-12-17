# Last updated: 12/17/2026, 12:04:00 AM
1class Solution:
2    def lastStoneWeightII(self, stones: list[int]) -> int:
3        
4        # Memoization
5        target = sum(stones) // 2
6        
7        memo = {}
8
9        def dfs(i, remaining):
10            if i == len(stones):
11                return 0
12
13            if (i, remaining) in memo:
14                return memo[(i, remaining)]
15
16            result = dfs(i + 1, remaining)
17
18            if stones[i] <= remaining:
19                result = max(
20                    result,
21                    stones[i] + dfs(i + 1, remaining - stones[i])
22                )
23
24            memo[(i, remaining)] = result
25            return memo[(i, remaining)]
26
27        best = dfs(0, target)
28
29        return sum(stones) - 2 * best