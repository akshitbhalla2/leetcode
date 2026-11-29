# Last updated: 11/29/2026, 1:50:24 AM
1class Solution:
2    def subsets(self, nums: list[int]) -> list[list[int]]:
3
4        result = [[]]
5        for num in nums:
6            result += [s + [num] for s in result]
7        
8        return result
9        