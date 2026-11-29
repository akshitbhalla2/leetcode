# Last updated: 11/29/2026, 3:16:27 AM
1class Solution:
2    def twoSum(self, nums: list[int], target: int) -> list[int]:
3
4        need = {}
5        for i, num in enumerate(nums):
6            if (target-num) in need:
7                return [need[target-num], i]
8            need[num] = i