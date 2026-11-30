# Last updated: 11/30/2026, 1:03:13 AM
1class Solution:
2    def hammingWeight(self, n: int) -> int:
3        return bin(n).count('1')
4        
5