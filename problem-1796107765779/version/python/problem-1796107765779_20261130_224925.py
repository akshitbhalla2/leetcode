# Last updated: 11/30/2026, 10:49:25 PM
1class Solution:
2    def uniquePaths(self, m: int, n: int) -> int:
3
4        grid = [[0] * n] * m
5        for r in range(m):
6            for c in range(n):
7                if (r == 0) or (c == 0):
8                    grid[r][c] = 1
9                else:
10                    grid[r][c] = grid[r-1][c] + grid[r][c-1]
11        
12        return grid[m-1][n-1]
13
14        