# Last updated: 12/10/2026, 12:02:38 AM
class Solution:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:

        # Approach 1: Backtracking with duplicate skipping
        # Time: O(n * n!) worst case, including copying each permutation
        # Space: O(n * n!) for the output; O(n) auxiliary recursion/path space
        nums.sort()
        result = []
        subset = []
        used = [False] * len(nums)

        def dfs():
            if len(subset) == len(nums):
                result.append(subset.copy())
                return

            for i in range(len(nums)):
                if used[i]:
                    continue

                if (i > 0) and (nums[i] == nums[i - 1]) and (not used[i - 1]):
                    continue

                subset.append(nums[i])
                used[i] = True

                dfs()

                subset.pop()
                used[i] = False

        dfs()
        return result
