# Last updated: 12/4/2026, 6:26:12 PM
1class Solution:
2    def trap(self, height: list[int]) -> int:
3
4        # observation:
5        # water[i] = max(min(lmax[i], rmax[i]) - height[i], 0)
6
7        n = len(height)
8
9        if n < 3:
10            return 0
11
12        lmax = [0] * n
13        rmax = [0] * n
14
15        lmax[0] = height[0]
16        for i in range(1, n):
17            lmax[i] = max(lmax[i - 1], height[i])
18
19        rmax[n - 1] = height[n -1]
20        for i in range(n-2, -1, -1):
21            rmax[i] = max(rmax[i + 1], height[i])
22
23        water = 0
24        for i in range(n):
25            water += max(min(lmax[i], rmax[i]) - height[i], 0)
26
27        return water