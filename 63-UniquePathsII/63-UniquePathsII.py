# Last updated: 11/30/2026, 11:20:18 PM

class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:

        # Tabulation (space optimized): O(rows * cols) time, O(min(rows, cols)) space
        rows, cols = len(obstacleGrid), len(obstacleGrid[0])

        lines = obstacleGrid if cols <= rows else zip(*obstacleGrid)

        dp = [0] * min(rows, cols)
        dp[0] = 1

        for line in lines:
            for i, blocked in enumerate(line):
                if blocked:
                    dp[i] = 0
                elif i > 0:
                    dp[i] += dp[i - 1]

        return dp[-1]

        # Memoization:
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
