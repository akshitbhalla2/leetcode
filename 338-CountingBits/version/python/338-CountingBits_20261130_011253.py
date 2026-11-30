# Last updated: 11/30/2026, 1:12:53 AM
1class Solution:
2    def countBits(self, n: int) -> list[int]:
3
4        # return [bin(i).count("1") for i in range(n+1)]
5
6        sums = []
7        for i in range(n + 1):
8            count = 0
9            num = i
10
11            while num:
12                num &= (num - 1)
13                count += 1
14
15            sums.append(count)
16
17        return sums
18
19
20        