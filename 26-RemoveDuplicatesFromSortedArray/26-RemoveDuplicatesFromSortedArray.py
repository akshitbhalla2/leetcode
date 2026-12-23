# Last updated: 12/4/2026, 2:44:02 AM
class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:

        # Approach 1: Two pointers
        # Time: O(n)
        # Space: O(1)
        left = 0
        for right in range(len(nums)):
            if nums[left] != nums[right]:
                left += 1
                nums[left] = nums[right]

        return left + 1