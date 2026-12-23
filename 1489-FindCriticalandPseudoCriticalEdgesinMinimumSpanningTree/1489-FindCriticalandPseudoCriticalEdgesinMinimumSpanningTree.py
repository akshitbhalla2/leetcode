# Last updated: 12/21/2026, 1:30:57 AM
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
    def findCriticalAndPseudoCriticalEdges(self, n: int, edges: list[list[int]]) -> list[list[int]]:

        # Approach 1: Re-run Kruskal with each edge skipped or forced
        # Time: O(E^2 log V)
        # Space: O(V + E)
        edges = [(u, v, w, i) for i, (u, v, w) in enumerate(edges)]
        edges.sort(key=lambda x: x[2])

        def kruskal(skip=-1, force=-1):
            uf = UnionFind(n)
            mst_cost = 0
            count = 0

            first = [e for e in edges if e[3] == force]

            for u, v, w, i in first + edges:
                if (i != skip) and uf.union(u, v):
                    mst_cost += w
                    count += 1

            return mst_cost if count == n - 1 else float('inf')

        best = kruskal()
        critical, pseudo = [], []

        for i in range(len(edges)):
            if kruskal(skip=i) > best:
                critical.append(i)
            elif kruskal(force=i) == best:
                pseudo.append(i)

        return [critical, pseudo]

        # # Approach 2: Equal-weight groups with bridge-finding after contraction
        # # Time: O(E * log(E) + E * alpha(V))
        # # Space: O(V + E)
        # # Contract components formed by lower-weight edges. In each weight group,
        # # bridges in the contracted graph are critical; non-bridges are pseudo-critical.
        # # Build the temporary graph only from edges joining distinct components.
