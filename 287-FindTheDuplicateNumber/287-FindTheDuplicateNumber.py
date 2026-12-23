# Last updated: 12/6/2026, 2:52:05 AM
class Solution:
    def findDuplicate(self, nums: list[int]) -> int:

        # Approach 1: Floyd's cycle detection
        # Time: O(n)
        # Space: O(1)
        # 1. Find intersection point inside the cycle
        slow = fast = 0
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]

            if slow == fast:
                break

        # 2. Find the entrance to the cycle
        slow = 0
        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]

        return slow
