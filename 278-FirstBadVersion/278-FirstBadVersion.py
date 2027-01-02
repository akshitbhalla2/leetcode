# Last updated: 12/22/2026, 7:52:31 PM
# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        lt, rt = 1, n

        while lt < rt:
            mid = (lt + rt) // 2
            if isBadVersion(mid):
                rt = mid
            else:
                lt = mid + 1

        # Time: O(log n)
        # Space: O(1)
        return lt