# Last updated: 12/9/2026, 11:57:50 PM
class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:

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

                subset.append(nums[i])
                used[i] = True

                dfs()

                subset.pop()
                used[i] = False

        dfs()
        return result
