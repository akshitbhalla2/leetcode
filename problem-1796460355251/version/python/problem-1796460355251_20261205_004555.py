# Last updated: 12/5/2026, 12:45:55 AM
1class Solution:
2    def pivotIndex(self, nums: list[int]) -> int:
3
4        total = sum(nums)
5        ltotal, rtotal = 0, total
6
7        for i, num in enumerate(nums):
8            rtotal = total - ltotal - num
9            if ltotal == rtotal:
10                return i
11            ltotal += num
12        
13        return -1
14        