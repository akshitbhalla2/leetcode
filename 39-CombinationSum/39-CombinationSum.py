# Last updated: 11/29/2026, 3:01:04 AM
class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:

        # # Approach 1: Memoization
        # # Time: O(S + M + R * (d + 1))
        # # S = memoized states; M = elements stored across cached combinations;
        # # R = output count; d = maximum output length
        # # Space: O(S + M) memo, O(R * (d + 1)) output, O(c + d) recursion
        # # c = len(candidates)
        # memo = {}
        #
        # def choose(i, remaining):
        #     if remaining == 0:
        #         return ((),)
        #     if i == len(candidates):
        #         return ()
        #
        #     key = (i, remaining)
        #     if key not in memo:
        #         combinations = []
        #         candidate = candidates[i]
        #
        #         if candidate <= remaining:
        #             combinations.extend(
        #                 (candidate,) + suffix
        #                 for suffix in choose(i, remaining - candidate)
        #             )
        #
        #         combinations.extend(choose(i + 1, remaining))
        #         memo[key] = tuple(combinations)
        #
        #     return memo[key]
        #
        # return [list(combination) for combination in choose(0, target)]

        # # Approach 2: Tabulation
        # # dp[total] stores combinations for that sum using processed candidates.
        # # Time: O(c * (target + 1) + P + R * (d + 1))
        # # P = elements stored across dp combinations; R = output count;
        # # d = maximum output length; c = len(candidates)
        # # Space: O(target + 1 + P + R * (d + 1))
        # dp = [[] for _ in range(target + 1)]
        # dp[0] = [()]
        #
        # for candidate in candidates:
        #     for total in range(candidate, target + 1):
        #         dp[total].extend(
        #             combination + (candidate,)
        #             for combination in dp[total - candidate]
        #         )
        #
        # return [list(combination) for combination in dp[target]]

        # Approach 3: Backtracking
        # Time: O(d * 2^(c + d)) upper bound, where c = len(candidates), d = target / min(candidates)
        # Space: O(c + d) auxiliary recursion/path space, excluding the output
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

        # # Approach 4: Backtracking with feasibility pruning
        # # Time: O(d * 2^(c + d)) upper bound, where c = len(candidates) and d = target / min(candidates)
        # # Space: O(c + d) auxiliary recursion/path space, excluding the output
        # result = []
        # subset = []
        #
        # def dfs(i, remaining):
        #     if remaining == 0:
        #         result.append(subset.copy())
        #         return
        #
        #     if i == len(candidates):
        #         return
        #
        #     if candidates[i] <= remaining:
        #         subset.append(candidates[i])
        #         dfs(i, remaining - candidates[i])
        #         subset.pop()
        #
        #     dfs(i + 1, remaining)
        #
        # dfs(0, target)
        # return result
