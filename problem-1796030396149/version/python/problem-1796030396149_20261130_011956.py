# Last updated: 11/30/2026, 1:19:56 AM
1class Solution:
2    def reverseBits(self, n: int) -> int:
3
4        result = 0
5
6        for _ in range(32):
7            result = (result << 1) | (n & 1)
8            n >>= 1
9
10        return result
11        