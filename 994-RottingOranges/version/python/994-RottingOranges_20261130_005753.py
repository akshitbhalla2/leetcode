# Last updated: 11/30/2026, 12:57:53 AM
1from collections import deque
2
3class Solution:
4    def orangesRotting(self, grid: list[list[int]]) -> int:
5        
6        rows, cols = len(grid), len(grid[0])
7
8        roots = []
9        fresh = 0
10        for r in range(rows):
11            for c in range(cols):
12                if grid[r][c] == 2:
13                    roots.append((r, c))
14                elif grid[r][c] == 1:
15                    fresh += 1
16
17        if fresh == 0:
18            return 0
19
20        queue = deque(roots)
21
22        directions = [(-1, 0), (0, -1), (0, 1), (1, 0)]
23
24        time = 0
25
26        while queue:
27
28            for _ in range(len(queue)):
29                r, c = queue.popleft()
30
31                for dr, dc in directions:
32                    nr, nc = r + dr, c + dc
33
34                    if (0 <= nr) and (nr < rows) and (0 <= nc) and (nc < cols) and (grid[nr][nc] == 1):
35                        queue.append((nr, nc))
36                        grid[nr][nc] = 2
37                        fresh -= 1
38
39            if queue:
40                time += 1
41
42        return time if fresh == 0 else -1
43
44
45
46