# Last updated: 12/5/2026, 3:53:47 PM
class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:

        # Approach 1: Prefix-sum frequency map
        # Time: O(n) average
        # Space: O(n)
        seen = {0: 1}
        count = 0

        ps = 0
        for i, num in enumerate(nums):
            ps += num

            count += seen.get(ps - k, 0)

            seen[ps] = seen.get(ps, 0) + 1

        return count
