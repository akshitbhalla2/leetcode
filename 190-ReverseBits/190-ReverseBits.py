# Last updated: 11/30/2026, 1:19:56 AM
class Solution:
    def reverseBits(self, n: int) -> int:

        # Approach 1: Shift and build the reversed 32-bit value
        # Time: O(1) for the fixed 32-bit width
        # Space: O(1)
        result = 0

        for _ in range(32):
            result = (result << 1) | (n & 1)
            n >>= 1

        return result