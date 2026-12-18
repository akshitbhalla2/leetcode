# Last updated: 12/18/2026, 1:57:49 AM
1class Solution:
2    def mincostTickets(self, days: list[int], costs: list[int]) -> int:
3        
4        # Memoization
5        memo = {}
6
7        def dfs(i):
8            if i == len(days):
9                return 0
10
11            if i in memo:
12                return memo[i]
13
14            memo[i] = float('inf')
15
16            for duration, cost in zip([1, 7, 30], costs):
17                j = bisect_left(days, days[i] + duration, i)
18                memo[i] = min(memo[i], cost + dfs(j))
19
20            return memo[i]
21
22        return dfs(0)
23
24        