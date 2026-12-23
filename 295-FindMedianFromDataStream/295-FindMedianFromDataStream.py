# Last updated: 12/6/2026, 4:18:48 AM
import heapq

class MedianFinder:

    # Approach 1: Two heaps
    # Time: addNum O(log n); findMedian O(1)
    # Space: O(n)
    def __init__(self):
        self.heap_left = []
        self.heap_right = []

    def addNum(self, num: int) -> None:
        heapq.heappush(self.heap_left, -num)
        heapq.heappush(self.heap_right, -heapq.heappop(self.heap_left))

        if len(self.heap_right) > len(self.heap_left):
            heapq.heappush(self.heap_left, -heapq.heappop(self.heap_right))

    def findMedian(self) -> float:
        if len(self.heap_left) > len(self.heap_right):
            return -self.heap_left[0]
        return (-self.heap_left[0] + self.heap_right[0]) / 2

    # Approach 2: AVL tree augmented with subtree sizes and duplicate counts
    # Time: addNum and findMedian O(log(n + 1)); Space: O(n)
    # n is the number of values added.

    # Approach 3: Fenwick tree of value frequencies, selecting ranks by binary lifting
    # Time: initialization O(U); addNum and findMedian O(log U)
    # Space: O(U), where U is the size of the bounded value range.


# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()