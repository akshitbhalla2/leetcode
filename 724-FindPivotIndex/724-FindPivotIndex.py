# Last updated: 12/5/2026, 12:45:55 AM
class Solution:
    def pivotIndex(self, nums: list[int]) -> int:

        # Approach 1: Running left and right sums
        # Time: O(n)
        # Space: O(1)
        total = sum(nums)
        ltotal, rtotal = 0, total

        for i, num in enumerate(nums):
            rtotal = total - ltotal - num
            if ltotal == rtotal:
                return i
            ltotal += num

        return -1
