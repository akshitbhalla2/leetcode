# Last updated: 12/3/2026, 1:49:22 AM
class Solution:
    def maxSubArray(self, nums: list[int]) -> int:

        # Observation:
        # At the end of every window, we have two options:
        # 1) Either include that number in the previous window
        # 2) Or start a new window at that number
        # We want whatever gives us maximum sum.
        # Starting fresh is better when the previous window's sum is negative.
        # Therefore, dp[i] = max(nums[i], dp[i - 1] + nums[i]) with base case dp[0] = nums[0]

        # Approach 1: Tabulation (space optimized)
        # Time: O(n)
        # Space: O(1)
        current = maximum = nums[0]
        for i in range(1, len(nums)):
            num = nums[i]
            current = max(num, current + num)
            maximum = max(maximum, current)

        return maximum

        # # Approach 2: Kadane's algorithm with subarray reconstruction
        # # Time: O(n)
        # # Space: O(n) for the returned slice; O(1) auxiliary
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


        # # Approach 3: Divide and conquer
        # # Time: O(n log n)
        # # Space: O(log n) recursion stack
        # def dfs(left, right):
        #     if left == right:
        #         return nums[left]

        #     mid = (left + right) // 2

        #     left_max = dfs(left, mid)
        #     right_max = dfs(mid + 1, right)

        #     # Maximum suffix of left half
        #     curr = 0
        #     left_suffix = float('-inf')
        #     for i in range(mid, left - 1, -1):
        #         curr += nums[i]
        #         left_suffix = max(left_suffix, curr)

        #     # Maximum prefix of right half
        #     curr = 0
        #     right_prefix = float('-inf')
        #     for i in range(mid + 1, right + 1):
        #         curr += nums[i]
        #         right_prefix = max(right_prefix, curr)

        #     return max(left_max, right_max, left_suffix + right_prefix)

        # return dfs(0, len(nums) - 1)


        # # Approach 4: Divide and conquer with subarray reconstruction
        # # Time: O(n log n)
        # # Space: O(log n) recursion stack, plus O(n) for the returned slice
        # def dfs(left, right):
        #     if left == right:
        #         return nums[left], left, right

        #     mid = (left + right) // 2

        #     left_result = dfs(left, mid)
        #     right_result = dfs(mid + 1, right)

        #     # Maximum suffix of left half
        #     curr = 0
        #     left_suffix = float('-inf')
        #     suffix_start = mid
        #     for i in range(mid, left - 1, -1):
        #         curr += nums[i]
        #         if curr > left_suffix:
        #             left_suffix = curr
        #             suffix_start = i

        #     # Maximum prefix of right half
        #     curr = 0
        #     right_prefix = float('-inf')
        #     prefix_end = mid + 1
        #     for i in range(mid + 1, right + 1):
        #         curr += nums[i]
        #         if curr > right_prefix:
        #             right_prefix = curr
        #             prefix_end = i

        #     cross_result = (left_suffix + right_prefix, suffix_start, prefix_end)

        #     return max(left_result, right_result, cross_result)

        # max_sum, start, end = dfs(0, len(nums) - 1)

        # return nums[start:end + 1]


        # # Approach 5: Memoization
        # # Time: O(n)
        # # Space: O(n) for the memo; O(1) recursion stack
        # # Indices are evaluated in order, so recursion reaches at most one earlier index.
        # memo = {}

        # def dfs(i):
        #     if i == 0:
        #         return nums[0]
        #     if i not in memo:
        #         memo[i] = max(nums[i], nums[i] + dfs(i - 1))
        #     return memo[i]

        # return max(dfs(i) for i in range(len(nums)))

        # Approach 6: Segment tree storing sums and maximum prefixes, suffixes,
        # and subarrays. Useful when point updates or range queries are added.
        # Time: O(n) build; O(log n) per point update or subarray query
        # Space: O(n)
