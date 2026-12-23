# Last updated: 12/3/2026, 9:31:32 PM
class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:

        # Approach 1: Sliding window
        # Time: O(n)
        # Space: O(1)
        min_length = float("inf")
        total = 0
        left = 0

        for right in range(len(nums)):
            total += nums[right]

            while total >= target:
                min_length = min(min_length, right - left + 1)
                total -= nums[left]
                left += 1

        return min_length if min_length != float("inf") else 0
