# Last updated: 11/30/2026, 2:11:56 AM
1class Solution:
2    def rob(self, nums: list[int]) -> int:
3
4        if len(nums) == 1:
5            return nums[0]
6
7        if len(nums) == 2:
8            return max(nums[0], nums[1])
9
10        dp = [nums[0], max(nums[0], nums[1])]
11
12        size = len(nums)
13        for i in range(2, size):
14            dp.append(max(dp[i-1], nums[i] + dp[i-2]))
15
16        return dp[-1]
17        