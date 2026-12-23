# Last updated: 11/29/2026, 9:58:20 PM

class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:

        rows, cols = len(grid), len(grid[0])

        # Approach 1: Depth-first search
        # Time: O(rows * cols)
        # Space: O(rows * cols) worst case for the recursion stack
        # A large island can make recursion depth O(rows * cols) and exceed Python's recursion limit.
        def dfs(r, c):
            if (r < 0) or (r == rows) or (c < 0) or (c == cols) or (grid[r][c] == 0):
                return

            nonlocal count
            count += 1

            grid[r][c] = 0

            dfs(r - 1, c)
            dfs(r + 1, c)
            dfs(r, c - 1)
            dfs(r, c + 1)

        max_ = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    continue

                count = 0
                dfs(r, c)
                max_ = max(max_, count)

        return max_
