# Last updated: 11/30/2026, 12:01:50 AM
1from collections import deque
2
3class Solution:
4    def shortestPathBinaryMatrix(self, grid: list[list[int]]) -> int:
5    
6        rows, cols = len(grid), len(grid[0])
7
8        if (grid[0][0] == 1) or (grid[rows - 1][cols - 1] == 1):
9            return -1
10
11        directions = [
12            (-1, -1), (-1,  0), (-1,  1),
13            ( 0, -1),           ( 0,  1),
14            ( 1, -1), ( 1,  0), ( 1,  1) 
15        ]
16
17        queue = deque([(0, 0)])
18
19        length = 0
20
21        while queue:
22
23            length += 1
24            
25            for _ in range(len(queue)):
26                r, c = queue.popleft() 
27
28                if (r == rows - 1) and (c == cols - 1):
29                    return length
30
31                for dr, dc in directions:
32                    nr, nc = r + dr, c + dc
33
34                    if (0 <= nr) and (nr < rows) and (0 <= nc) and (nc < cols) and (grid[nr][nc] == 0):
35                        queue.append((nr, nc))
36                        grid[nr][nc] = 1
37
38        return -1
39
40
41