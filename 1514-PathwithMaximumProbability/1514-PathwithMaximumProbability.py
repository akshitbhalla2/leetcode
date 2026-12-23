# Last updated: 12/21/2026, 12:23:00 AM
import heapq


class Solution:
    def maxProbability(self, n: int, edges: list[list[int]], succProb: list[float], start_node: int, end_node: int) -> float:

        # Approach 1: Dijkstra's algorithm with a max-heap
        # Time: O((V + E) log V)
        # Space: O(V + E)
        graph = {i: [] for i in range(n)}

        for (u, v), p in zip(edges, succProb):
            graph[u].append((v, p))
            graph[v].append((u, p))

        prob = {start_node: 1.0}
        heap = [(-1.0, start_node)]

        while heap:
            neg_p, u = heapq.heappop(heap)
            p = -neg_p

            if p < prob[u]:
                continue

            if u == end_node:
                return p

            for v, weight in graph[u]:
                new_prob = p * weight

                if new_prob > prob.get(v, 0):
                    prob[v] = new_prob
                    heapq.heappush(heap, (-new_prob, v))

        return 0.0
