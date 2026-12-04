# Last updated: 12/3/2026, 9:31:32 PM
1class Solution:
2    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
3
4        min_length = float("inf")
5        total = 0
6        left = 0
7
8        for right in range(len(nums)):
9            total += nums[right]
10
11            while total >= target:
12                min_length = min(min_length, right - left + 1)
13                total -= nums[left]
14                left += 1
15
16        return min_length if min_length != float("inf") else 0
17