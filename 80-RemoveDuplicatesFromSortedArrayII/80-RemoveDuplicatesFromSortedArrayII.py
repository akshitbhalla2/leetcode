# Last updated: 12/4/2026, 11:24:51 PM
class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:

        # Approach 1: Two pointers
        # Time: O(n)
        # Space: O(1)
        if len(nums) <= 1:
            return len(nums)

        left = 1

        for right in range(2, len(nums)):
            if nums[left - 1] != nums[right]:
                left += 1
                nums[left] = nums[right]

        return left + 1
