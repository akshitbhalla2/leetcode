# Last updated: 4/19/2026, 11:23:23 PM
class Solution:
    def rob(self, nums: List[int]) -> int:

        size = len(nums)

        if size == 1:
            return nums[0]

        # # Memoization: O(n) time and space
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

        # Tabulation (space optimized): O(n) time, O(1) space
        def rob_linear(start, end):
            two_back = one_back = 0

            for i in range(start, end):
                two_back, one_back = one_back, max(one_back, two_back + nums[i])

            return one_back

        return max(rob_linear(0, size - 1), rob_linear(1, size))