# Last updated: 12/9/2026, 1:16:43 AM
1class Solution:
2    def longestConsecutive(self, nums: list[int]) -> int:
3
4        numSet = set(nums)
5        longest = 0
6
7        for num in numSet:
8            if num - 1 not in numSet:
9                length = 1
10
11                while num + length in numSet:
12                    length += 1
13
14                longest = max(longest, length)
15
16        return longest