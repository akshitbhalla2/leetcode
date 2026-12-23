# Last updated: 12/23/2026, 12:43:18 AM
class Solution:
    def rob(self, nums: List[int]) -> int:

        size = len(nums)

        if size == 1:
            return nums[0]

        # # Approach 1: Memoization
        # # Time: O(n)
        # # Space: O(n) for the memo and recursion stack
        # def rob_linear(start, end):
        #     memo = {}
        #
        #     def dfs(i):
        #         if i >= end:
        #             return 0
        #         if i not in memo:
        #             memo[i] = max(dfs(i + 1), nums[i] + dfs(i + 2))
        #         return memo[i]
        #
        #     return dfs(start)
        #
        # return max(rob_linear(0, size - 1), rob_linear(1, size))

        # Approach 2: Tabulation (space optimized)
        # Time: O(n)
        # Space: O(1)
        def rob_linear(start, end):
            two_back = one_back = 0

            for i in range(start, end):
                two_back, one_back = one_back, max(one_back, two_back + nums[i])

            return one_back

        return max(rob_linear(0, size - 1), rob_linear(1, size))