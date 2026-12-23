# Last updated: 11/30/2026, 12:57:53 AM
from collections import deque

class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:

        # Approach 1: Multi-source breadth-first search
        # Time: O(rows * cols)
        # Space: O(rows * cols)
        rows, cols = len(grid), len(grid[0])

        roots = []
        fresh = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    roots.append((r, c))
                elif grid[r][c] == 1:
                    fresh += 1

        if fresh == 0:
            return 0

        queue = deque(roots)

        directions = [(-1, 0), (0, -1), (0, 1), (1, 0)]

        time = 0

        while queue:

            for _ in range(len(queue)):
                r, c = queue.popleft()

                for dr, dc in directions:
                    nr, nc = r + dr, c + dc

                    if (0 <= nr) and (nr < rows) and (0 <= nc) and (nc < cols) and (grid[nr][nc] == 1):
                        queue.append((nr, nc))
                        grid[nr][nc] = 2
                        fresh -= 1

            if queue:
                time += 1

        return time if fresh == 0 else -1
