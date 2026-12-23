# Last updated: 12/22/2026, 7:52:31 PM
1# The isBadVersion API is already defined for you.
2# def isBadVersion(version: int) -> bool:
3
4class Solution:
5    def firstBadVersion(self, n: int) -> int:
6
7        lo, hi = 1, n
8
9        while lo < hi:
10            mid = (lo + hi) // 2
11            if isBadVersion(mid):
12                hi = mid        # mid could be the first bad one
13            else:
14                lo = mid + 1    # first bad one is after mid
15
16        return lo