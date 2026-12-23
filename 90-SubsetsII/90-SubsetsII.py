# Last updated: 12/9/2026, 11:15:09 PM
class Solution:
    def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:

        # Approach 1: Backtracking with duplicate skipping
        # Time: O(n * 2^n)
        # Space: O(n * 2^n) for results; O(n) auxiliary recursion/path space
        nums.sort()
        result = []
        subset = []

        def dfs(i):
            result.append(subset.copy())

            for j in range(i, len(nums)):
                if j > i and nums[j] == nums[j - 1]:
                    continue

                subset.append(nums[j])
                dfs(j + 1)
                subset.pop()

        dfs(0)
        return result

        # # Approach 2: Backtracking with duplicate skipping and a set
        # # Time: O(n * 2^n)
        # # Space: O(n * 2^n) for results; O(n) auxiliary recursion/path space
        # nums.sort()
        # result = set()
        # subset = []
        #
        # def dfs(i):
        #     if i == len(nums):
        #         result.add(tuple(subset))
        #         return
        #
        #     subset.append(nums[i])
        #     dfs(i + 1)
        #     subset.pop()
        #
        #     while i + 1 < len(nums) and nums[i] == nums[i + 1]:
        #         i += 1
        #     dfs(i + 1)
        #
        # dfs(0)
        # return [list(r) for r in result]
