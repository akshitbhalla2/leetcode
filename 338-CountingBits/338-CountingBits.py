# Last updated: 11/30/2026, 1:17:18 AM
class Solution:
    def countBits(self, n: int) -> list[int]:

        # # Approach 1: Convert each number to binary and count
        # # Time: O(n log n)
        # # Space: O(n) for the output
        # return [bin(i).count("1") for i in range(n+1)]

        # # Approach 2: Brian Kernighan's algorithm for each number
        # # Time: O(n log n) worst case
        # # Space: O(n) for the output
        # sums = []
        # for i in range(n + 1):
        #     count = 0
        #     num = i

        #     while num:
        #         num &= (num - 1)
        #         count += 1

        #     sums.append(count)

        # return sums

        # Approach 3: Tabulation
        # Time: O(n)
        # Space: O(n)
        dp = [0] * (n + 1)
        sub = 1

        for i in range(1, n + 1):
            if sub * 2 == i:
                sub = i

            dp[i] = dp[i - sub] + 1
            # Alternatively: dp[i] = dp[i >> 1] + (i & 1)

        return dp

        # # Approach 4: Memoization
        # # Time: O(n)
        # # Space: O(n) for the memo and output; O(1) recursion stack
        # # Numbers are evaluated in order, so num >> 1 is already memoized.
        # memo = {0: 0}

        # def dfs(num):
        #     if num not in memo:
        #         memo[num] = dfs(num >> 1) + (num & 1)
        #     return memo[num]

        # return [dfs(num) for num in range(n + 1)]