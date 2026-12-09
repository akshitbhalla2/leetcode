# Last updated: 12/9/2026, 1:23:38 AM
1class UnionFind:
2    def __init__(self, n):
3        self.parent = list(range(n))
4        self.size = [1] * n
5
6    def find(self, x):
7        if self.parent[x] != x:
8            self.parent[x] = self.find(self.parent[x])
9        return self.parent[x]
10
11    def union(self, x, y):
12        px, py = self.find(x), self.find(y)
13
14        if px == py:
15            return False
16
17        self.parent[px] = py
18
19        self.size[py] += self.size[px]
20
21        return True
22
23class Solution:
24    def longestConsecutive(self, nums: list[int]) -> int:
25
26        # numSet = set(nums)
27        # longest = 0
28
29        # for num in numSet:
30        #     if num - 1 not in numSet:
31        #         length = 1
32
33        #         while num + length in numSet:
34        #             length += 1
35
36        #         longest = max(longest, length)
37
38        # return longest
39
40        if not nums:
41            return 0
42
43        numToIndex = {num: i for i, num in enumerate(set(nums))}
44        uf = UnionFind(len(numToIndex))
45
46        for num, i in numToIndex.items():
47            if num + 1 in numToIndex:
48                uf.union(i, numToIndex[num + 1])
49
50        return max(uf.size[uf.find(i)] for i in range(len(numToIndex)))