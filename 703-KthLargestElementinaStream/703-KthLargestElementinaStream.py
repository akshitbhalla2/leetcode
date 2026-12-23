# Last updated: 11/29/2026, 4:52:46 PM
import heapq

class KthLargest:

    # Approach 1: Min-heap containing the largest k values
    # Time: __init__ O(n log k); add O(log k)
    # Space: O(k)
    def __init__(self, k: int, nums: list[int]):
        self.k = k
        self.heap = []
        for num in nums:
            heapq.heappush(self.heap, num)
            if len(self.heap) > self.k:
                heapq.heappop(self.heap)

    def add(self, val: int) -> int:
        heapq.heappush(self.heap, val)
        if len(self.heap) > self.k:
            heapq.heappop(self.heap)
        return self.heap[0]

    # Approach 2: AVL tree augmented with subtree sizes and duplicate counts
    # Time: __init__ O(m log(m + 1)); add O(log(n + 1))
    # Space: O(n), where m is the initial count and n is the count so far.

    # Approach 3: Fenwick tree of frequencies over the bounded value range
    # Select the kth largest rank by binary lifting.
    # Time: __init__ O(m + U) with linear construction; add O(log U)
    # Space: O(U), where U is the size of the value range.

# Your KthLargest object will be instantiated and called as such:
# obj = KthLargest(k, nums)
# param_1 = obj.add(val)
