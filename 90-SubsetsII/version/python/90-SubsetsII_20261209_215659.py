# Last updated: 12/9/2026, 9:56:59 PM
1class Solution:
2    def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:
3
4        nums.sort()
5        result = set()
6        subset = []
7        
8        def dfs(i):
9            if i == len(nums):
10                result.add(tuple(subset))
11                return
12            
13            subset.append(nums[i])
14            dfs(i + 1)
15
16            subset.pop()
17            dfs(i + 1)
18
19        dfs(0)
20        return [list(r) for r in result]