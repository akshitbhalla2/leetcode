# Last updated: 12/7/2026, 9:35:19 PM
1import heapq
2
3class Solution:
4    def findMaximizedCapital(self, k: int, w: int, profits: list[int], capital: list[int]) -> int:
5
6        projects = sorted(zip(capital, profits))
7        n = len(capital)
8        max_heap = []
9
10        i = 0
11        for _ in range(k):
12            while (i < n) and (projects[i][0] <= w):
13                heapq.heappush(max_heap, -projects[i][1])
14                i += 1
15
16            if not max_heap:
17                break
18
19            w -= heapq.heappop(max_heap)
20
21        return w
22