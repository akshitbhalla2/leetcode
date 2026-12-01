# Last updated: 11/30/2026, 11:19:37 PM
1class Solution:
2    def uniquePaths(self, m: int, n: int) -> int:
3
4        grid = [[0 for c in range(n)] for r in range(m)]
5
6        for r in range(m):
7            for c in range(n):
8                if (r == 0) or (c == 0):
9                    grid[r][c] = 1
10                else:
11                    grid[r][c] = grid[r-1][c] + grid[r][c-1]
12        
13        return grid[m-1][n-1]
14
15        