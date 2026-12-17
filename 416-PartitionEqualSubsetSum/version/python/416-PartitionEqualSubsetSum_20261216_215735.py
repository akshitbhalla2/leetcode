# Last updated: 12/16/2026, 9:57:35 PM
1class Solution:
2    def canPartition(self, nums: list[int]) -> bool:
3
4        # Memoization
5        total = sum(nums)
6
7        if total % 2:
8            return False
9
10        target = total // 2
11        memo = {}
12        
13        def dfs(i, remaining):
14
15            if i == len(nums):
16                return remaining == 0
17
18            if (i, remaining) in memo:
19                return memo[(i, remaining)]
20
21            memo[(i, remaining)] = dfs(i + 1, remaining - nums[i]) or dfs(i + 1, remaining)
22
23            return memo[(i, remaining)]
24
25        return dfs(0, target)
26
27        # # Tabulation (Space Optimized)
28        # total = sum(nums)
29
30        # if total % 2:
31        #     return False
32
33        # target = total // 2
34        # dp = [False] * (target + 1)
35        # dp[0] = True
36
37        # for num in nums:
38        #     for s in range(target, num - 1, -1):
39        #         dp[s] |= dp[s - num]
40
41        # return dp[target]
42