# Last updated: 11/15/2026, 3:09:22 AM
class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        # Approach 1: In-place compaction
        # Time: O(n)
        # Space: O(1)
        k = 0
        for num in nums:
            if num != val:
                nums[k] = num
                k += 1
        return k
