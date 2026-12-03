# Last updated: 12/3/2026, 3:10:48 PM

class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:

        # seen = {}

        # for i, num in enumerate(nums):
        #     if (num in seen) and (abs(i - seen[num]) <= k):
        #         return True

        #     seen[num] = i

        # return False

        window = set()
        for i, num in enumerate(nums):
            if num in window:
                return True

            window.add(num)

            if len(window) > k:
                window.remove(nums[i - k])

        return False

        # # For a circular array:
        # n = len(nums)
        # last_seen = {}

        # for i, num in enumerate(nums):
        #     if num in last_seen:
        #         j = last_seen[num]

        #         if min(i - j, n - (i - j)) <= k:
        #             return True

        #     last_seen[num] = i

        # return False
