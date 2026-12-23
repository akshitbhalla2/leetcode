# Last updated: 12/9/2026, 11:16:02 PM
class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:

        # # Approach 1: Memoization
        # # Time: O(n * 2^n) worst case when materializing cached combinations
        # # Space: O(n * 2^n) worst case for cached combinations and output
        # memo = {}

        # def choose(start, remaining):
        #     if remaining == 0:
        #         return ((),)
        #     if n - start + 1 < remaining:
        #         return ()

        #     key = (start, remaining)
        #     if key not in memo:
        #         combinations = []
        #         for value in range(start, n - remaining + 2):
        #             for suffix in choose(value + 1, remaining - 1):
        #                 combinations.append((value,) + suffix)
        #         memo[key] = tuple(combinations)

        #     return memo[key]

        # return [list(combination) for combination in choose(1, k)]

        # # Approach 2: Tabulation
        # # dp[size] stores combinations of that size using values processed so far.
        # # Time: O(n * 2^n) worst case when materializing intermediate combinations
        # # Space: O(n * 2^n) worst case for intermediate combinations and output
        # dp = [[] for _ in range(k + 1)]
        # dp[0] = [()]

        # for value in range(1, n + 1):
        #     for size in range(min(k, value), 0, -1):
        #         dp[size].extend(
        #             combination + (value,) for combination in dp[size - 1]
        #         )

        # return [list(combination) for combination in dp[k]]

        # Approach 3: Backtracking
        # Time: O(n * sum(C(n, r) for r in range(k)) + k * C(n, k))
        # Space: O(k * C(n, k)) for the output; O(k) auxiliary recursion/path space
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

        # # Approach 4: Backtracking with pruning
        # # Time: O(k * C(n, k))
        # # Space: O(k * C(n, k)) for the output; O(k) auxiliary recursion/path space
        # result = []
        # subset = []
        #
        # def dfs(i):
        #     remaining = k - len(subset)
        #     if remaining == 0:
        #         result.append(subset.copy())
        #         return
        #     if n - i + 1 < remaining:
        #         return
        #
        #     for j in range(i, n - remaining + 2):
        #         subset.append(j)
        #         dfs(j + 1)
        #         subset.pop()
        #
        # dfs(1)
        # return result
