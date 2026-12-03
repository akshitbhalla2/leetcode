# Last updated: 12/3/2026, 2:56:24 PM
1class Solution:
2    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
3
4        seen = {}
5
6        for i, num in enumerate(nums):
7            if (num in seen) and (abs(i - seen[num]) <= k):
8                return True
9
10            seen[num] = i
11
12        return False
13        
14
15