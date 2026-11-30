# Last updated: 11/29/2026, 3:08:15 AM
class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:

        seen = set()
        for num in nums:
            if num in seen:
                return True
            seen.add(num)

        return False