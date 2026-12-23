# Last updated: 11/29/2026, 3:18:36 AM
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:

        # Approach 1: Hash table
        # Time: O(n) average
        # Space: O(n)
        seen = {}
        for i, num in enumerate(nums):
            if (target-num) in seen:
                return [seen[target-num], i]
            seen[num] = i