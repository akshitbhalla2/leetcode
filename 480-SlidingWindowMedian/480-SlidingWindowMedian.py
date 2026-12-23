# Last updated: 12/21/2026, 7:44:23 PM
from sortedcontainers import SortedList  # add/remove/index: O(log k) approximately


class Solution:
    def medianSlidingWindow(self, nums: list[int], k: int) -> list[float]:
        # Approach 1: Sorted multiset
        # Time: O(n * log(k + 1)) approximately
        # Space: O(k) auxiliary, plus O(n - k + 1) for the output
        window = SortedList(nums[:k])  # Initialize sorted window
        result = []

        for i in range(k, len(nums)):
            result.append((window[(k - 1) // 2] + window[k // 2]) / 2)
            window.remove(nums[i - k])  # O(log k)
            window.add(nums[i])         # O(log k)

        result.append((window[(k - 1) // 2] + window[k // 2]) / 2)
        return result

        # 2 Heaps + Lazy Deletion and Treap are other approaches

        # Approach 2: AVL tree augmented with subtree sizes and duplicate counts
        # Time: O(n log(k + 1))
        # Space: O(k) auxiliary, plus O(n - k + 1) for the output

        # Approach 3: Fenwick tree of frequencies over compressed values
        # Select median ranks by binary lifting.
        # Time: O(n log(n + 1)), including coordinate compression
        # Space: O(n) auxiliary, plus O(n - k + 1) for the output
