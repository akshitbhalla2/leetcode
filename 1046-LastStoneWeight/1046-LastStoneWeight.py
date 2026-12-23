# Last updated: 11/29/2026, 5:13:47 PM
import heapq

class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:

        # Approach 1: Max-heap
        # Time: O(n log n)
        # Space: O(n)
        heap = []
        for wt in stones:
            heapq.heappush(heap, -wt)

        while len(heap) > 1:
            y = -heapq.heappop(heap)
            x = -heapq.heappop(heap)

            if x != y:
                heapq.heappush(heap, -(y - x))

        return -heap[0] if heap else 0
