# Last updated: 12/6/2026, 4:18:48 AM
1import heapq
2
3class MedianFinder:
4
5    def __init__(self):
6        self.heap_left = []
7        self.heap_right = []
8
9    def addNum(self, num: int) -> None:
10        heapq.heappush(self.heap_left, -num)
11        heapq.heappush(self.heap_right, -heapq.heappop(self.heap_left))
12
13        if len(self.heap_right) > len(self.heap_left):
14            heapq.heappush(self.heap_left, -heapq.heappop(self.heap_right))
15
16    def findMedian(self) -> float:
17        if len(self.heap_left) > len(self.heap_right):
18            return -self.heap_left[0]
19        return (-self.heap_left[0] + self.heap_right[0]) / 2
20
21
22# Your MedianFinder object will be instantiated and called as such:
23# obj = MedianFinder()
24# obj.addNum(num)
25# param_2 = obj.findMedian()