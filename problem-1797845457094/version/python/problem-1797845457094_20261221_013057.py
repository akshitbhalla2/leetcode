# Last updated: 12/21/2026, 1:30:57 AM
1class UnionFind:
2    def __init__(self, n):
3        self.parent = list(range(n))
4
5    def find(self, x):
6        if self.parent[x] != x:
7            self.parent[x] = self.find(self.parent[x])
8        return self.parent[x]
9
10    def union(self, x, y):
11        px, py = self.find(x), self.find(y)
12
13        if px == py:
14            return False
15
16        self.parent[px] = py
17        return True
18
19class Solution:
20    def findCriticalAndPseudoCriticalEdges(self, n: int, edges: list[list[int]]) -> list[list[int]]:
21
22        edges = [(u, v, w, i) for i, (u, v, w) in enumerate(edges)]
23        edges.sort(key=lambda x: x[2])
24
25        def kruskal(skip=-1, force=-1):
26            uf = UnionFind(n)
27            mst_cost = 0
28            count = 0
29
30            first = [e for e in edges if e[3] == force]
31
32            for u, v, w, i in first + edges:
33                if (i != skip) and uf.union(u, v):
34                    mst_cost += w
35                    count += 1
36
37            return mst_cost if count == n - 1 else float('inf')
38
39        best = kruskal()
40        critical, pseudo = [], []
41
42        for i in range(len(edges)):
43            if kruskal(skip=i) > best:
44                critical.append(i)
45            elif kruskal(force=i) == best:
46                pseudo.append(i)
47
48        return [critical, pseudo]