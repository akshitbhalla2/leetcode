# Last updated: 12/5/2026, 1:45:07 AM
class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:

        # Approach 1: Prefix and suffix products
        # Time: O(n)
        # Space: O(1) auxiliary, excluding the O(n) output
        n = len(nums)
        answer = [1] * n

        prefix = 1
        for i in range(n):
            answer[i] = prefix
            prefix *= nums[i]

        suffix = 1
        for i in range(n - 1, -1, -1):
            answer[i] *= suffix
            suffix *= nums[i]

        return answer