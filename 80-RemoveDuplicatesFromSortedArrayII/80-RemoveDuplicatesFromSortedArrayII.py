# Last updated: 12/4/2026, 11:24:51 PM
class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:

        # Approach 1: Two pointers
        # Time: O(n)
        # Space: O(1)
        k = 0
        for num in nums:
            if k < 2 or num != nums[k - 2]:
                nums[k] = num
                k += 1

        return k
