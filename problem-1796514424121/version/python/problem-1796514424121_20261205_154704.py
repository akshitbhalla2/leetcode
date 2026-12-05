# Last updated: 12/5/2026, 3:47:04 PM
1class Solution:
2    def subarraySum(self, nums: List[int], k: int) -> int:
3
4        seen = {0: 1}
5        count = 0
6
7        ps = 0
8        for i, num in enumerate(nums):
9            ps += num
10
11            if ps - k in seen:
12                count += seen[ps- k]
13
14            seen[ps] = seen.get(ps, 0) + 1
15
16        return count
17        
18            
19        