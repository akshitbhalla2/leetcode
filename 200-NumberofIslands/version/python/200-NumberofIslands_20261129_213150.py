# Last updated: 11/29/2026, 9:31:50 PM
1class Solution:
2    def numIslands(self, grid: List[List[str]]) -> int:
3
4        rows, cols = len(grid), len(grid[0])
5
6        visited = set()
7
8        def dfs(r, c):
9            if (r < 0) or (r == rows) or (c < 0) or (c == cols) or (grid[r][c] == "0") or ((r, c) in visited):
10                return
11
12            visited.add((r, c))
13
14            dfs(r - 1, c)
15            dfs(r + 1, c)
16            dfs(r, c - 1)
17            dfs(r, c + 1)
18
19        count = 0
20        for r in range(rows):
21            for c in range(cols):
22                if (grid[r][c] == "0") or ((r, c) in visited):
23                    continue
24                dfs(r, c)
25                count += 1
26        
27        return count