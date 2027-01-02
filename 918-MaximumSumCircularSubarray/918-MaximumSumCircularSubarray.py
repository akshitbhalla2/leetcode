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

        # Approach 1: Tabulation (space optimized) - Kadane's Algorithm
        # Time: O(n)
        # Space: O(1)
        cur_max = maximum = nums[0]
        cur_min = minimum = nums[0]
        total = nums[0]

        for i in range(1, len(nums)):
            num = nums[i]
            cur_max = max(num, cur_max + num)
            maximum = max(maximum, cur_max)

            cur_min = min(num, cur_min + num)
            minimum = min(minimum, cur_min)

            total += num

        if maximum < 0:
            return maximum

        return max(maximum, total - minimum)

        # # Approach 2: Memoization
        # # Time: O(n)
        # # Space: O(n) for the memo tables; O(1) recursion stack
        # # Indices are evaluated in order, so recursion reaches at most one earlier index.
        # max_memo = {0: nums[0]}
        # min_memo = {0: nums[0]}

        # def max_ending(i):
        #     if i not in max_memo:
        #         max_memo[i] = max(nums[i], nums[i] + max_ending(i - 1))
        #     return max_memo[i]

        # def min_ending(i):
        #     if i not in min_memo:
        #         min_memo[i] = min(nums[i], nums[i] + min_ending(i - 1))
        #     return min_memo[i]

        # maximum = max(max_ending(i) for i in range(len(nums)))
        # if maximum < 0:
        #     return maximum
        # minimum = min(min_ending(i) for i in range(len(nums)))
        # return max(maximum, sum(nums) - minimum)

        # Approach 3: Segment tree storing sums and maximum/minimum prefixes,
        # suffixes, and subarrays. Useful when point updates are added.
        # Time: O(n) build; O(1) full-array query; O(log n) per point update
        # Space: O(n)
