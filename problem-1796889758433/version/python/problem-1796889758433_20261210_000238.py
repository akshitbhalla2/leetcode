# Last updated: 12/10/2026, 12:02:38 AM
1class Solution:
2    def permuteUnique(self, nums: list[int]) -> list[list[int]]:
3        
4        nums.sort()
5        result = []
6        subset = []
7        used = [False] * len(nums)
8
9        def dfs():
10            if len(subset) == len(nums):
11                result.append(subset.copy())
12                return
13            
14            for i in range(len(nums)):
15                if used[i]:
16                    continue
17
18                if (i > 0) and (nums[i] == nums[i - 1]) and (not used[i - 1]):
19                    continue 
20
21                subset.append(nums[i])
22                used[i] = True
23
24                dfs()
25
26                subset.pop()
27                used[i] = False
28
29        dfs()
30        return result