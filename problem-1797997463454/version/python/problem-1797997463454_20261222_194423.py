# Last updated: 12/22/2026, 7:44:23 PM
1from sortedcontainers import SortedList  # add/remove: O(log k), indexing: O(1)
2
3class Solution:
4    def medianSlidingWindow(self, nums: list[int], k: int) -> list[float]:
5        window = SortedList(nums[:k])  # Initialize sorted window
6        result = []
7
8        for i in range(k, len(nums)):
9            result.append((window[(k - 1) // 2] + window[k // 2]) / 2)
10            window.remove(nums[i - k])  # O(log k)
11            window.add(nums[i])         # O(log k)
12
13        result.append((window[(k - 1) // 2] + window[k // 2]) / 2)
14        return result
15
16        # 2 Heaps + Lazy Deletion and Treap are other approaches
17