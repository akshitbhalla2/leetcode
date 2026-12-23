# Last updated: 12/21/2026, 7:44:23 PM
from sortedcontainers import SortedList  # add/remove: O(log k), indexing: O(1)


class Solution:
    def medianSlidingWindow(self, nums: list[int], k: int) -> list[float]:
        window = SortedList(nums[:k])  # Initialize sorted window
        result = []

        for i in range(k, len(nums)):
            result.append((window[(k - 1) // 2] + window[k // 2]) / 2)
            window.remove(nums[i - k])  # O(log k)
            window.add(nums[i])         # O(log k)

        result.append((window[(k - 1) // 2] + window[k // 2]) / 2)
        return result

        # 2 Heaps + Lazy Deletion and Treap are other approaches
