# Last updated: 11/29/2026, 3:01:04 AM
1class Solution:
2    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
3
4        result = []
5        subset = []
6
7        def dfs(i):
8            if sum(subset) == target:
9                result.append(subset.copy())
10                return
11            
12            if (i == len(candidates)) or (sum(subset) > target):
13                return
14
15            subset.append(candidates[i])
16            dfs(i)
17
18            subset.pop()
19            dfs(i + 1)
20
21        dfs(0)
22        return result
23        