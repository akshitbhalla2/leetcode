# Last updated: 12/4/2026, 2:44:02 AM
class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:

        # Approach 1: Two pointers
        # Time: O(n)
        # Space: O(1)
        k = 0
        for num in nums:
            if k < 1 or num != nums[k - 1]:
                nums[k] = num
                k += 1

        return k