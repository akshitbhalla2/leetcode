# Last updated: 11/30/2026, 12:01:50 AM
from collections import deque

class Solution:
    def shortestPathBinaryMatrix(self, grid: list[list[int]]) -> int:

        # Approach 1: Breadth-first search
        # Time: O(rows * cols)
        # Space: O(rows * cols)
        rows, cols = len(grid), len(grid[0])

        if (grid[0][0] == 1) or (grid[rows - 1][cols - 1] == 1):
            return -1

        queue = deque([(0, 0)])

        directions = [
            (-1, -1), (-1, 0), (-1, 1),
            (0, -1), (0, 1),
            (1, -1), (1, 0), (1, 1)
        ]

        length = 0

        while queue:

            length += 1

            for _ in range(len(queue)):
                r, c = queue.popleft()

                if (r == rows - 1) and (c == cols - 1):
                    return length

                for dr, dc in directions:
                    nr, nc = r + dr, c + dc

                    if (0 <= nr) and (nr < rows) and (0 <= nc) and (nc < cols) and (grid[nr][nc] == 0):
                        queue.append((nr, nc))
                        grid[nr][nc] = 1

        return -1
