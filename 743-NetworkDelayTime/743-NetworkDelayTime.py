# Last updated: 12/20/2026, 11:11:58 PM
import heapq


class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:

        # Approach 1: Dijkstra's algorithm with a min-heap
        # Time: O((V + E) log V)
        # Space: O(V + E)
        # graph construction
        graph = {i: [] for i in range(1, n + 1)}

        for u, v, w in times:
            graph[u].append((v, w))

        dist = {k: 0}
        heap = [(0, k)]

        while heap:
            d, u = heapq.heappop(heap)

            if d > dist[u]:
                continue

            for v, weight in graph[u]:
                new_dist = d + weight

                if new_dist < dist.get(v, float('inf')):
                    dist[v] = new_dist
                    heapq.heappush(heap, (new_dist, v))

        if len(dist) < n:
            return -1

        return max(dist.values())
