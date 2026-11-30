# Last updated: 11/30/2026, 1:10:47 AM
1class Solution:
2    def hammingWeight(self, n: int) -> int:
3        # return bin(n).count('1')
4        
5        count = 0
6
7        while n:
8            n &= (n - 1)
9            count += 1
10
11        return count
12        
13