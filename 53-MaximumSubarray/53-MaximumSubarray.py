# Last updated: 12/2/2026, 2:31:00 AM
class Solution:
    def maxSubArray(self, nums: list[int]) -> int:

        # Observation:
        # At the end of every window, we have two options:
        # 1) Either include that number in the previous window
        # 2) Or start a new window at that number
        # We want whatever gives us maximum sum.
        # (including a negative number to an existing window will always bring down the current sum so a new window never starts there)
        # Therefore, dp[i] = max(nums[i], dp[i - 1] + nums[i]) with base case dp[0] = nums[0]

        current = maximum = nums[0]
        for num in nums[1:]:
            current = max(num, current + num)
            maximum = max(maximum, current)

        # current = maximum = nums[0]

        # start = best_start = best_end = 0

        # for i in range(1, len(nums)):
        #     if nums[i] > current + nums[i]:
        #         current = nums[i]
        #         start = i
        #     else:
        #         current += nums[i]

        #     if current > maximum:
        #         maximum = current
        #         best_start = start
        #         best_end = i

        # return nums[best_start:best_end + 1]

        return maximum


