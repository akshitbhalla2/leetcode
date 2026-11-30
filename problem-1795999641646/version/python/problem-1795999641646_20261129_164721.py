# Last updated: 11/29/2026, 4:47:21 PM
1import heapq
2
3class KthLargest:
4
5    def __init__(self, k: int, nums: list[int]):
6        self.k = k
7        heap = []
8        for num in nums:
9            heapq.heappush(heap, num)
10            if len(heap) > k:
11                heapq.heappop(heap)
12        self.heap = heap
13
14    def add(self, val: int) -> int:
15        heapq.heappush(self.heap, val)
16        if len(self.heap) > self.k:
17            heapq.heappop(self.heap)
18        return self.heap[0]
19
20# Your KthLargest object will be instantiated and called as such:
21# obj = KthLargest(k, nums)
22# param_1 = obj.add(val)