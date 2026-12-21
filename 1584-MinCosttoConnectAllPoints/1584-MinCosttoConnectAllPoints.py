# Last updated: 12/21/2026, 1:33:07 AM
# import heapq

class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        px, py = self.find(x), self.find(y)

        if px == py:
            return False

        self.parent[px] = py
        return True


class Solution:
    def minCostConnectPoints(self, points: list[list[int]]) -> int:

        # # Prim
        # n = len(points)

        # visited = set()
        # heap = [(0, 0)]
        # mst_cost = 0

        # while heap:
        #     weight, u = heapq.heappop(heap)

        #     if u in visited:
        #         continue

        #     visited.add(u)
        #     mst_cost += weight

        #     for v in range(n):
        #         if v not in visited:
        #             x1, y1 = points[u]
        #             x2, y2 = points[v]
        #             w = abs(x1 - x2) + abs(y1 - y2)
        #             heapq.heappush(heap, (w, v))

        # return mst_cost

        # Kruskal
        n = len(points)
        edges = []

        for i in range(n):
            for j in range(i + 1, n):
                x1, y1 = points[i]
                x2, y2 = points[j]
                w = abs(x1 - x2) + abs(y1 - y2)
                edges.append((i, j, w))

        edges.sort(key=lambda x: x[2])

        uf = UnionFind(n)
        mst_cost = 0
        count = 0

        for u, v, w in edges:
            if uf.union(u, v):
                mst_cost += w
                count += 1

            if count == n - 1:
                break

        return mst_cost
