# Last updated: 12/16/2026, 10:00:32 PM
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
23        # if (abs(target) > total) or ((total + target) % 2):
24        #     return 0
25
26        # goal = (total + target) // 2
27        # dp = [1] + [0] * goal  # dp[s] = number of subsets with sum s
28
29        # for n in nums:
30        #     for s in range(goal, n - 1, -1):  # backwards: use each number once
31        #         dp[s] += dp[s - n]
32
33        # return dp[goal]