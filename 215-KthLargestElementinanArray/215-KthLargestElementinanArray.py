# Last updated: 11/29/2026, 5:22:30 PM
import heapq

class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:

        heapq.heapify(nums)

        while len(nums) > k:
            heapq.heappop(nums)

        return nums[0]
