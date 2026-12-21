# Last updated: 12/21/2026, 12:50:29 AM
1import heapq
2
3class Solution:
4    def minCostConnectPoints(self, points: list[list[int]]) -> int:
5
6        n = len(points)
7
8        visited = set()
9        heap = [(0, 0)]
10        mst_cost = 0
11
12        while heap:
13            weight, u = heapq.heappop(heap)
14
15            if u in visited:
16                continue
17
18            visited.add(u)
19            mst_cost += weight
20
21            for v in range(n):
22                if v not in visited:
23                    x1, y1 = points[u]
24                    x2, y2 = points[v]
25                    w = abs(x1 - x2) + abs(y1 - y2)
26                    heapq.heappush(heap, (w, v))
27
28        return mst_cost