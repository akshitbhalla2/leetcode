# Last updated: 11/29/2026, 5:20:03 PM
1import heapq
2
3class Solution:
4    def findKthLargest(self, nums: list[int], k: int) -> int:
5        
6        heapq.heapify(nums)
7        
8        size = len(nums)
9        for _ in range(size):
10            if len(nums) > k:
11                heapq.heappop(nums)
12
13        return nums[0]