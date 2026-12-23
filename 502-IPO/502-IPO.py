# Last updated: 12/7/2026, 9:35:19 PM
import heapq

class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: list[int], capital: list[int]) -> int:

        # Approach 1: Sort by required capital and use a max-heap for available profits
        # Time: O(n log n); each project enters and leaves the heap at most once
        # Space: O(n)
        projects = sorted(zip(capital, profits))
        n = len(capital)
        max_heap = []

        i = 0
        for _ in range(k):
            while (i < n) and (projects[i][0] <= w):
                heapq.heappush(max_heap, -projects[i][1])
                i += 1

            if not max_heap:
                break

            w -= heapq.heappop(max_heap)

        return w
