# Last updated: 11/29/2026, 3:08:15 AM
1class Solution:
2    def containsDuplicate(self, nums: list[int]) -> bool:
3
4        seen = set()
5        for num in nums:
6            if num in seen:
7                return True
8            seen.add(num)
9        
10        return False