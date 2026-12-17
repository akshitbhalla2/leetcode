# Last updated: 12/16/2026, 10:43:56 PM
1class Solution:
2    def findMaxForm(self, strs: list[str], m: int, n: int) -> int:
3
4        # Memoization
5        memo = {}
6
7        def dfs(i, zeros, ones):
8            if i == len(strs):
9                return 0
10
11            if (i, zeros, ones) in memo:
12                return memo[(i, zeros, ones)]
13
14            z = strs[i].count('0')
15            o = strs[i].count('1')
16
17            # Exclude
18            result = dfs(i + 1, zeros, ones)
19
20            # Include, if within capacity
21            if (z <= zeros) and (o <= ones):
22                result = max(result, 1 + dfs(i + 1, zeros - z, ones - o))
23
24            memo[(i, zeros, ones)] = result
25            return result
26
27        return dfs(0, m, n)