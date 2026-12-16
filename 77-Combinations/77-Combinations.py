# Last updated: 12/9/2026, 11:16:02 PM
class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:

        result = []
        subset = []

        def dfs(i):
            if len(subset) == k:
                result.append(subset.copy())
                return

            for j in range(i, n + 1):
                subset.append(j)
                dfs(j + 1)
                subset.pop()

        dfs(1)
        return result

        # # If duplicate combinations need to be excluded
        # nums.sort()
        # result = []
        # subset = []

        # def dfs(i):
        #     if len(subset) == k:
        #         result.append(subset.copy())
        #         return

        #     for j in range(i, len(nums)):
        #         if j > i and nums[j] == nums[j - 1]:
        #             continue

        #         subset.append(nums[j])
        #         dfs(j + 1)
        #         subset.pop()

        # dfs(0)
        # return result
