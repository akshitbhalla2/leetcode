# Last updated: 12/3/2026, 2:06:53 PM

class Solution:
    def maxSubarraySumCircular(self, nums: list[int]) -> int:

        # Circular array property:
        # next element of nums[i] is nums[(i + 1) % n]
        # previous element of nums[i] is nums[(i - 1 + n) % n]
        # d elements after nums[i] is nums[(i + d) % n]
        # d elements before nums[i] is nums[(i - d + n) % n]
        # circular distance between nums[i] and nums[j] is min(abs(i - j), n - abs(i - j))

        # Observations:
        # Either the solution array will wrap or it will not wrap.
        # If it doesn't wrap then the max-subarray will be in the regular array.
        # If it wraps then the min-subarray will be in the regular array.

        cur_max = maximum = nums[0]
        cur_min = minimum = nums[0]
        total = nums[0]

        for num in nums[1:]:
            cur_max = max(num, cur_max + num)
            maximum = max(maximum, cur_max)

            cur_min = min(num, cur_min + num)
            minimum = min(minimum, cur_min)

            total += num

        if maximum < 0:
            return maximum

        return max(maximum, total - minimum)
