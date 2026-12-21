# Last updated: 12/20/2026, 11:11:58 PM
1import heapq
2
3class Solution:
4    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
5
6        # graph construction
7        graph = {i: [] for i in range(1, n + 1)}
8
9        for u, v, w in times:
10            graph[u].append((v, w))
11
12        dist = {k: 0}
13        heap = [(0, k)]
14
15        while heap:
16            d, u = heapq.heappop(heap)
17
18            if d > dist[u]:
19                continue
20
21            for v, weight in graph[u]:
22                new_dist = d + weight
23
24                if new_dist < dist.get(v, float('inf')):
25                    dist[v] = new_dist
26                    heapq.heappush(heap, (new_dist, v))
27
28        if len(dist) < n:
29            return -1
30
31        return max(dist.values())