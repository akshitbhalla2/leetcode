# Last updated: 11/29/2026, 3:01:04 AM
class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:

        result = []
        subset = []

        def dfs(i):
            if sum(subset) == target:
                result.append(subset.copy())
                return

            if (i == len(candidates)) or (sum(subset) > target):
                return

            subset.append(candidates[i])
            dfs(i)

            subset.pop()
            dfs(i + 1)

        dfs(0)
        return result
