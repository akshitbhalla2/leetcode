# Last updated: 12/4/2026, 2:34:27 AM
class Solution:
    def maxTurbulenceSize(self, arr: list[int]) -> int:

        # # Approach 1: Memoization
        # # Time: O(n)
        # # Space: O(n) for the memo; O(1) recursion stack
        # # Indices are evaluated in order, so recursion reaches at most one earlier index.
        # memo = {}
        #
        # def dfs(i, direction):
        #     if i == 0:
        #         return 1
        #
        #     key = (i, direction)
        #     if key not in memo:
        #         if direction == 1 and arr[i] > arr[i - 1]:
        #             memo[key] = dfs(i - 1, -1) + 1
        #         elif direction == -1 and arr[i] < arr[i - 1]:
        #             memo[key] = dfs(i - 1, 1) + 1
        #         else:
        #             memo[key] = 1
        #     return memo[key]
        #
        # return max(
        #     dfs(i, direction)
        #     for i in range(len(arr))
        #     for direction in (1, -1)
        # )

        # # Approach 2: Tabulation (space optimized)
        # # Time: O(n)
        # # Space: O(1)
        # up = down = best = 1
        #
        # for i in range(1, len(arr)):
        #     if arr[i] > arr[i - 1]:
        #         up, down = down + 1, 1
        #     elif arr[i] < arr[i - 1]:
        #         up, down = 1, up + 1
        #     else:
        #         up = down = 1
        #     best = max(best, up, down)
        #
        # return best

        # Approach 3: Sliding window
        # Time: O(n)
        # Space: O(1)
        max_length = 1
        left = 0
        prev = 0

        for right in range(len(arr)):

            curr = (arr[right] > arr[right - 1]) - (arr[right] < arr[right - 1])

            if curr == 0:
                left = right
            elif curr == prev:
                left = right - 1

            prev = curr
            max_length = max(max_length, right - left + 1)

        return max_length
