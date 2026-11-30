# Last updated: 11/30/2026, 1:19:56 AM
class Solution:
    def reverseBits(self, n: int) -> int:

        result = 0

        for _ in range(32):
            result = (result << 1) | (n & 1)
            n >>= 1

        return result