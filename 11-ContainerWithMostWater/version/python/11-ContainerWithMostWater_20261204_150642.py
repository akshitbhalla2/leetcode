# Last updated: 12/4/2026, 3:06:42 PM
1class Solution:
2    def maxArea(self, height: list[int]) -> int:
3        
4        left, right = 0, len(height) -1
5        max_area = 0
6
7        while left < right:
8            area = (right - left) * min(height[left], height[right])
9            max_area = max(max_area, area)
10
11            if height[left] < height[right]:
12                left += 1
13            else:
14                right -= 1
15
16        return max_area