# Last updated: 12/8/2026, 11:33:24 PM
1class Solution:
2    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:
3
4        n = len(edges)
5        parent = list(range(n + 1))
6        # size = [1] * (n + 1)
7        # rank = [0] * (n + 1)
8
9        def find(x):
10            # Path compression: O(α(n)) amortized with union by size/rank
11            if parent[x] != x:
12                parent[x] = find(parent[x])
13            return parent[x]
14
15            # Path halving: O(α(n)) amortized with union by size/rank
16            # while parent[x] != x:
17            #     parent[x] = parent[parent[x]]
18            #     x = parent[x]
19            # return x
20
21            # Path splitting: O(α(n)) amortized with union by size/rank
22            # while parent[x] != x:
23            #     p = parent[x]
24            #     parent[x] = parent[p]
25            #     x = p
26            # return x
27
28        def union(x, y):
29            px, py = find(x), find(y)
30
31            if px == py:
32                return False
33
34            # Naive union: O(log n) amortized per operation with path compression
35            parent[px] = py
36
37            # Union by size / weight: O(α(n)) amortized
38            # if size[px] < size[py]:
39            #     px, py = py, px
40            # parent[py] = px
41            # size[px] += size[py]
42
43            # Union by rank: O(α(n)) amortized
44            # if rank[px] < rank[py]:
45            #     px, py = py, px
46            # parent[py] = px
47            # if rank[px] == rank[py]:
48            #     rank[px] += 1
49
50            return True
51
52        for u, v in edges:
53            if not union(u, v):
54                return [u, v]