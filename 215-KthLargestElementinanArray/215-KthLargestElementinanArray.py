# Last updated: 11/29/2026, 5:22:30 PM
import heapq

class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:

        # Approach 1: Min-heap of all values, then remove the smallest
        # Time: O(n + (n - k) log n)
        # Space: O(1) auxiliary; heapify modifies nums in place
        heapq.heapify(nums)

        while len(nums) > k:
            heapq.heappop(nums)

        return nums[0]

        # # Approach 2: Size-k min-heap
        # # Time: O(k + (n - k) * log(k + 1))
        # # Space: O(k) auxiliary
        # heap = nums[:k]
        # heapq.heapify(heap)
        #
        # for i in range(k, len(nums)):
        #     if nums[i] > heap[0]:
        #         heapq.heapreplace(heap, nums[i])
        #
        # return heap[0]

        # # Approach 3: Randomized three-way Quickselect
        # # Time: O(n) expected; O(n^2) worst case
        # # Space: O(1) auxiliary; partitions nums in place
        # import random
        #
        # target = len(nums) - k
        # left, right = 0, len(nums) - 1
        #
        # while left <= right:
        #     pivot = nums[random.randrange(left, right + 1)]
        #     lower, current, upper = left, left, right
        #
        #     while current <= upper:
        #         if nums[current] < pivot:
        #             nums[lower], nums[current] = nums[current], nums[lower]
        #             lower += 1
        #             current += 1
        #         elif nums[current] > pivot:
        #             nums[current], nums[upper] = nums[upper], nums[current]
        #             upper -= 1
        #         else:
        #             current += 1
        #
        #     if target < lower:
        #         right = lower - 1
        #     elif target > upper:
        #         left = upper + 1
        #     else:
        #         return nums[target]
        #
        # raise ValueError("k must be between 1 and len(nums)")
