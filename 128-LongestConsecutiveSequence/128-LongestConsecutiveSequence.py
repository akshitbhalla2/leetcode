# Last updated: 12/9/2026, 1:24:43 AM
class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [1] * n

    # A deep parent chain can make recursion depth O(n) before path compression.
    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        px, py = self.find(x), self.find(y)

        if px == py:
            return False

        self.parent[px] = py

        self.size[py] += self.size[px]

        return True


class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:

        # # Approach 1: Hash set, starting only at sequence beginnings
        # # Time: O(n) average
        # # Space: O(n)
        # numSet = set(nums)
        # longest = 0

        # for num in numSet:
        #     if num - 1 not in numSet:
        #         length = 1

        #         while num + length in numSet:
        #             length += 1

        #         longest = max(longest, length)

        # return longest

        # Approach 2: Union-Find with path compression
        # Time: O(n log n) amortized with path compression only
        # Space: O(n)
        if not nums:
            return 0

        numToIndex = {num: i for i, num in enumerate(set(nums))}
        uf = UnionFind(len(numToIndex))

        for num, i in numToIndex.items():
            if num + 1 in numToIndex:
                uf.union(i, numToIndex[num + 1])

        return max(uf.size[uf.find(i)] for i in range(len(numToIndex)))