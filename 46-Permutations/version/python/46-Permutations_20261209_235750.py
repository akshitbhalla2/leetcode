# Last updated: 12/9/2026, 11:57:50 PM
1class Solution:
2    def permute(self, nums: list[int]) -> list[list[int]]:
3
4        result = []
5        subset = []
6        used = [False] * len(nums)
7
8        def dfs():
9            if len(subset) == len(nums):
10                result.append(subset.copy())
11                return
12
13            for i in range(len(nums)):
14                if used[i]:
15                    continue
16                
17                subset.append(nums[i])
18                used[i] = True
19
20                dfs()
21
22                subset.pop()
23                used[i] = False
24
25        dfs()
26        return result    