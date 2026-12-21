# Last updated: 12/21/2026, 12:23:00 AM
1import heapq
2
3class Solution:
4    def maxProbability(self, n: int, edges: list[list[int]], succProb: list[float], start_node: int, end_node: int) -> float:
5
6        graph = {i: [] for i in range(n)}
7
8        for (u, v), p in zip(edges, succProb):
9            graph[u].append((v, p))
10            graph[v].append((u, p))
11
12        prob = {start_node: 1.0}
13        heap = [(-1.0, start_node)]
14
15        while heap:
16            neg_p, u = heapq.heappop(heap)
17            p = -neg_p
18
19            if p < prob[u]:
20                continue
21
22            if u == end_node:
23                return p
24
25            for v, weight in graph[u]:
26                new_prob = p * weight
27
28                if new_prob > prob.get(v, 0):
29                    prob[v] = new_prob
30                    heapq.heappush(heap, (-new_prob, v))
31
32        return 0.0