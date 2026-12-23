# Last updated: 12/21/2026, 12:06:40 AM
import heapq


class Solution:
    def swimInWater(self, grid: list[list[int]]) -> int:

        # Approach 1: Dijkstra's algorithm for the minimax path
        # Time: O(n^2 log n)
        # Space: O(n^2)
        # Observation:
        # Many ways to go from (0, 0) to (n - 1, n - 1) but the path whose maximum elevation is the minimum is the best (minimax path problem)

        n = len(grid)
        src = (0, 0)
        dst = (n - 1, n - 1)

        dist = {src: grid[0][0]}
        heap = [(grid[0][0], src)]

        while heap:
            d, (r, c) = heapq.heappop(heap)

            if d > dist[(r, c)]:
                continue

            if (r, c) == dst:
                return d

            for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                nr, nc = r + dr, c + dc

                if (0 <= nr) and (nr < n) and (0 <= nc) and (nc < n):
                    new_dist = max(d, grid[nr][nc])

                    if new_dist < dist.get((nr, nc), float('inf')):
                        dist[(nr, nc)] = new_dist
                        heapq.heappush(heap, (new_dist, (nr, nc)))

        return -1
