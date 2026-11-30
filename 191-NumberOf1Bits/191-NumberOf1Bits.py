# Last updated: 11/30/2026, 1:17:18 AM
class Solution:
    def hammingWeight(self, n: int) -> int:

        # return bin(n).count('1')

        count = 0

        while n:
            n &= (n - 1)
            count += 1

        return count