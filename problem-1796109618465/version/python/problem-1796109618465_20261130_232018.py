# Last updated: 11/30/2026, 11:20:18 PM
1class Solution:
2    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
3
4        rows, cols = len(obstacleGrid), len(obstacleGrid[0])
5
6        grid = [[0 for c in range(cols)] for r in range(rows)]
7        
8        rflag = 1
9        for c in range(cols):
10            if obstacleGrid[0][c] == 1:
11                rflag = 0
12            grid[0][c] = rflag
13
14        cflag = 1
15        for r in range(rows):
16            if obstacleGrid[r][0] == 1:
17                cflag = 0            
18            grid[r][0] = cflag
19        
20        for r in range(1, rows):
21            for c in range(1, cols):
22                if obstacleGrid[r][c] == 1:
23                    grid[r][c] = 0
24                else:
25                    grid[r][c] = grid[r][c-1] + grid[r-1][c]
26
27        return grid[rows-1][cols-1]