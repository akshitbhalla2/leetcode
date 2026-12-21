# Last updated: 12/21/2026, 12:06:40 AM
1import heapq
2
3class Solution:
4    def swimInWater(self, grid: list[list[int]]) -> int:
5
6        # Observation:
7        # Many ways to go from (0, 0) to (n - 1, n - 1) but the path whose maximum elevation is the minimum is the best (minimax path problem)
8
9        n = len(grid)
10        src = (0, 0)
11        dst = (n - 1, n - 1)
12
13        dist = {src: grid[0][0]}
14        heap = [(grid[0][0], src)]
15
16        while heap:
17            d, (r, c) = heapq.heappop(heap)
18
19            if d > dist[(r, c)]:
20                continue
21
22            if (r, c) == dst:
23                return d
24
25            for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
26                nr, nc = r + dr, c + dc
27
28                if (0 <= nr) and (nr < n) and (0 <= nc) and (nc < n):
29                    new_dist = max(d, grid[nr][nc])
30
31                    if new_dist < dist.get((nr, nc), float('inf')):
32                        dist[(nr, nc)] = new_dist
33                        heapq.heappush(heap, (new_dist, (nr, nc)))
34                        
35        return -1
36        