# Last updated: 11/26/2026, 9:40:43 PM
import heapq

class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        
        # # Approach 1: Sort by distance
        # # Time: O(n log n)
        # # Space: O(n) for the sorted result
        # points = sorted(points, key=lambda p: (p[0]**2 + p[1]**2)**0.5)
        # return points[:k]

        # Approach 2: Max-heap of the k closest points
        # Time: O(n log k)
        # Space: O(k)
        heap = []
        for x, y in points:
            # Squared distance preserves ordering, so no square root is needed.
            dist = x**2 + y**2
            heapq.heappush(heap, (-dist, [x, y]))

            if len(heap) > k:
                heapq.heappop(heap)

        return [point for _, point in heap]

        # Approach 3 (not implemented): Quickselect averages O(n) time, O(n^2) worst case, O(1) auxiliary space.
