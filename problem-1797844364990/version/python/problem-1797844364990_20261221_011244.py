# Last updated: 12/21/2026, 1:12:44 AM
1# import heapq
2
3class UnionFind:
4    def __init__(self, n):
5        self.parent = list(range(n))
6
7    def find(self, x):
8        if self.parent[x] != x:
9            self.parent[x] = self.find(self.parent[x])
10        return self.parent[x]
11
12    def union(self, x, y):
13        px, py = self.find(x), self.find(y)
14
15        if px == py:
16            return False
17
18        self.parent[px] = py
19        return True
20
21class Solution:
22    def minCostConnectPoints(self, points: list[list[int]]) -> int:
23
24        # # Prim
25        # n = len(points)
26
27        # visited = set()
28        # heap = [(0, 0)]
29        # mst_cost = 0
30
31        # while heap:
32        #     weight, u = heapq.heappop(heap)
33
34        #     if u in visited:
35        #         continue
36
37        #     visited.add(u)
38        #     mst_cost += weight
39
40        #     for v in range(n):
41        #         if v not in visited:
42        #             x1, y1 = points[u]
43        #             x2, y2 = points[v]
44        #             w = abs(x1 - x2) + abs(y1 - y2)
45        #             heapq.heappush(heap, (w, v))
46
47        # return mst_cost
48
49        # Kruskal
50        n = len(points)
51        edges = []
52
53        for i in range(n):
54            for j in range(i + 1, n):
55                x1, y1 = points[i]
56                x2, y2 = points[j]
57                weight = abs(x1 - x2) + abs(y1 - y2)
58                edges.append((i, j, weight))
59
60        edges.sort(key=lambda x: x[2])
61
62        uf = UnionFind(n)
63        mst_cost = 0
64        count = 0
65
66        for u, v, weight in edges:
67            if uf.union(u, v):
68                mst_cost += weight
69                count += 1
70
71                # if count == n - 1:
72                #     break
73
74        return mst_cost
75