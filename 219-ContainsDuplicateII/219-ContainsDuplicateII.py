# Last updated: 12/3/2026, 3:10:48 PM

class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:

        # # Approach 1: Last-seen index map
        # # Time: O(n) average
        # # Space: O(n)
        # seen = {}

        # for i, num in enumerate(nums):
        #     if (num in seen) and (abs(i - seen[num]) <= k):
        #         return True

        #     seen[num] = i

        # return False

        # Approach 2: Sliding window set
        # Time: O(n) average
        # Space: O(min(n, k + 1))
        window = set()
        for i, num in enumerate(nums):
            if num in window:
                return True

            window.add(num)

            if len(window) > k:
                window.remove(nums[i - k])

        return False

        # # Approach 3: Last-seen index map for circular distance
        # # Time: O(n) average
        # # Space: O(n)
        # # For a circular array:
        # n = len(nums)
        # first_seen = {}
        # last_seen = {}

        # for i, num in enumerate(nums):
        #     if num in last_seen:
        #         if i - last_seen[num] <= k or n - (i - first_seen[num]) <= k:
        #             return True
        #     else:
        #         first_seen[num] = i
        #     last_seen[num] = i

        # return False
