# Last updated: 11/29/2026, 9:58:20 PM
1class Solution:
2    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
3
4        rows, cols = len(grid), len(grid[0])
5
6        def dfs(r, c):
7            if (r < 0) or (r == rows) or (c < 0) or (c == cols) or (grid[r][c] == 0):
8                return
9            
10            nonlocal count
11            count += 1
12
13            grid[r][c] = 0
14        
15            dfs(r - 1, c)
16            dfs(r + 1, c)
17            dfs(r, c - 1)
18            dfs(r, c + 1)
19
20        max_ = 0
21        for r in range(rows):
22            for c in range(cols):
23                if grid[r][c] == 0:
24                    continue
25
26                count = 0
27                dfs(r, c)
28                max_ = max(max_, count)
29
30        return max_