# Last updated: 12/4/2026, 2:34:27 AM
1class Solution:
2    def maxTurbulenceSize(self, arr: list[int]) -> int:
3
4        max_length = 1
5        left = 0
6        prev = 0
7
8        for right in range(len(arr)):
9
10            curr = (arr[right] > arr[right - 1]) - (arr[right] < arr[right - 1]) 
11
12            if curr == 0:
13                left = right
14            elif curr == prev:
15                left = right - 1
16
17            prev = curr
18            max_length = max(max_length, right - left + 1)
19        
20        return max_length