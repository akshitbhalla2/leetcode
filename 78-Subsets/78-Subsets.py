# Last updated: 11/29/2026, 2:43:12 AM
class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:

        # # Approach 1: Iteratively extend the list of subsets
        # # Time: O(n * 2^n)
        # # Space: O(n * 2^n) for the output
        # result = [[]]
        # for num in nums:
        #     result += [s + [num] for s in result]

        # return result

        # Approach 2: Backtracking
        # Time: O(n * 2^n)
        # Space: O(n * 2^n) for the output; O(n) auxiliary recursion/path space
        result = []
        subset = []

        def dfs(i):
            if  i == len(nums):
                result.append(subset.copy())
                return

            subset.append(nums[i])
            dfs(i + 1)

            subset.pop()
            dfs(i + 1)

        dfs(0)
        return result
