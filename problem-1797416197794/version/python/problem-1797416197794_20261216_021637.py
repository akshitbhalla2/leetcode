# Last updated: 12/16/2026, 2:16:37 AM
1class Solution:
2    def findTargetSumWays(self, nums: list[int], target: int) -> int:
3
4        # Memoization
5        memo = {}
6        
7        def dfs(i, remaining):
8
9            if i == len(nums):
10                return 1 if remaining == 0 else 0
11
12            if (i, remaining) in memo:
13                return memo[(i, remaining)]
14
15            memo[(i, remaining)] = dfs(i + 1, remaining - nums[i]) + dfs(i + 1, remaining + nums[i])
16
17            return memo[(i, remaining)]
18
19        return dfs(0, target)
20
21        # # Tabulation 
22        # total = sum(nums)
23
24        # if total % 2:
25        #     return False
26
27        # target = total // 2
28        # dp = [False] * (target + 1)
29        # dp[0] = True
30
31        # for num in nums:
32        #     for s in range(target, num - 1, -1):
33        #         dp[s] |= dp[s - num]
34
35        # return dp[target]
36