# Last updated: 11/30/2026, 2:19:53 AM
class Solution:
    def rob(self, nums: list[int]) -> int:

        if len(nums) == 1:
            return nums[0]

        if len(nums) == 2:
            return max(nums[0], nums[1])

        prv = nums[0]
        cur = max(nums[0], nums[1])

        for i in range(2, len(nums)):
            prv, cur = cur, max(cur, nums[i] + prv)

        return cur


