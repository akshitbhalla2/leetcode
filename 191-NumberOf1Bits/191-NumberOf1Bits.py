# Last updated: 11/30/2026, 1:17:18 AM
class Solution:
    def hammingWeight(self, n: int) -> int:

        # # Approach 1: Convert to binary and count
        # # Time: O(b)
        # # Space: O(b) for the binary string
        # return bin(n).count('1')

        # Approach 2: Brian Kernighan's algorithm
        # Time: O(p), where p is the number of set bits
        # Space: O(1)
        count = 0

        while n:
            n &= (n - 1)
            count += 1

        return count