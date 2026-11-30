# Last updated: 11/30/2026, 1:17:18 AM
class Solution:
    def countBits(self, n: int) -> list[int]:

        # return [bin(i).count("1") for i in range(n+1)]

        # sums = []
        # for i in range(n + 1):
        #     count = 0
        #     num = i

        #     while num:
        #         num &= (num - 1)
        #         count += 1

        #     sums.append(count)

        # return sums

        dp = [0] * (n + 1)
        sub = 1

        for i in range(1, n + 1):
            if sub * 2 == i:
                sub = i

            dp[i] = dp[i - sub] + 1

        return dp