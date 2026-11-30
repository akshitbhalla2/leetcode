# Last updated: 11/29/2026, 5:13:47 PM
1import heapq
2
3class Solution:
4    def lastStoneWeight(self, stones: list[int]) -> int:
5
6        heap = []
7        for wt in stones:
8            heapq.heappush(heap, -wt)
9
10        while len(heap) > 1:
11            y = -heapq.heappop(heap)
12            x = -heapq.heappop(heap)
13
14            if x != y:
15                heapq.heappush(heap, -(y-x))
16
17        return -heap[0] if heap else 0
18