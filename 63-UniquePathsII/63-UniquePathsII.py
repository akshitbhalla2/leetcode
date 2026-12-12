# Last updated: 11/30/2026, 11:20:18 PM

class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:

        rows, cols = len(obstacleGrid), len(obstacleGrid[0])

        # Tabulation (2D DP):
        grid = [[0 for c in range(cols)] for r in range(rows)]

        rflag = 1
        for c in range(cols):
            if obstacleGrid[0][c] == 1:
                rflag = 0
            grid[0][c] = rflag

        cflag = 1
        for r in range(rows):
            if obstacleGrid[r][0] == 1:
                cflag = 0
            grid[r][0] = cflag

        for r in range(1, rows):
            for c in range(1, cols):
                if obstacleGrid[r][c] == 1:
                    grid[r][c] = 0
                else:
                    grid[r][c] = grid[r][c - 1] + grid[r - 1][c]

        return grid[rows - 1][cols - 1]

        # Memoization alternative (top-down DP):
        # rows, cols = len(obstacleGrid), len(obstacleGrid[0])
        # memo = {}

        # def dfs(r, c):
        #     if r >= rows or c >= cols or obstacleGrid[r][c] == 1:
        #         return 0
        #     if r == rows - 1 and c == cols - 1:
        #         return 1
        #     if (r, c) not in memo:
        #         memo[(r, c)] = dfs(r + 1, c) + dfs(r, c + 1)
        #     return memo[(r, c)]

        # return dfs(0, 0)
