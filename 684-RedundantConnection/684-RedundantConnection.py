# Last updated: 12/8/2026, 11:33:24 PM
class Solution:
    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:

        n = len(edges)
        parent = list(range(n + 1))
        # size = [1] * (n + 1)
        # rank = [0] * (n + 1)

        # Approach 1: Union-Find with path compression
        # Time: O(n log n) amortized with path compression only
        # Space: O(n)
        # The active naive union can create deep chains that exceed Python's recursion limit.
        def find(x):
            # Path compression: O(α(n)) amortized with union by size/rank
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

            # Path halving: O(α(n)) amortized with union by size/rank
            # while parent[x] != x:
            #     parent[x] = parent[parent[x]]
            #     x = parent[x]
            # return x

            # Path splitting: O(α(n)) amortized with union by size/rank
            # while parent[x] != x:
            #     p = parent[x]
            #     parent[x] = parent[p]
            #     x = p
            # return x

        def union(x, y):
            px, py = find(x), find(y)

            if px == py:
                return False

            # Naive union: O(log n) amortized per operation with path compression
            parent[px] = py

            # Union by size / weight: O(α(n)) amortized
            # if size[px] < size[py]:
            #     px, py = py, px
            # parent[py] = px
            # size[px] += size[py]

            # Union by rank: O(α(n)) amortized
            # if rank[px] < rank[py]:
            #     px, py = py, px
            # parent[py] = px
            # if rank[px] == rank[py]:
            #     rank[px] += 1

            return True

        for u, v in edges:
            if not union(u, v):
                return [u, v]
