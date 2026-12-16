# Last updated: 12/16/2026, 1:53:06 AM
1class Solution:
2    def canPartition(self, nums: list[int]) -> bool:
3
4        total = sum(nums)
5
6        if total % 2:
7            return False
8
9        target = total // 2
10        memo = {}
11        
12        def dfs(i, remaining):
13            if remaining == 0:
14                return True
15
16            if (i == len(nums)) or (remaining < 0):
17                return False
18
19            if (i, remaining) in memo:
20                return memo[(i, remaining)]
21
22            memo[(i, remaining)] = dfs(i + 1, remaining - nums[i]) or dfs(i + 1, remaining)
23
24            return memo[(i, remaining)]
25
26        return dfs(0, target)