# Last updated: 11/29/2026, 3:08:15 AM
class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:

        # Approach 1: Hash set
        # Time: O(n) average
        # Space: O(n)
        seen = set()
        for num in nums:
            if num in seen:
                return True
            seen.add(num)

        return False

        # # Approach 2: Compare lengths after deduplication
        # # Time: O(n) average
        # # Space: O(n)
        # return len(nums) != len(set(nums))