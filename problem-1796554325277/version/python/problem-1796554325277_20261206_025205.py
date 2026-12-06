# Last updated: 12/6/2026, 2:52:05 AM
1class Solution:
2    def findDuplicate(self, nums: list[int]) -> int:
3
4        # 1. Find intersection point inside the cycle
5        slow = fast = 0
6        while True:
7            slow = nums[slow]
8            fast = nums[nums[fast]]
9
10            if slow == fast:
11                break
12
13        # 2. Find the entrance to the cycle
14        slow = 0
15        while slow != fast:
16            slow = nums[slow]
17            fast = nums[fast]
18
19        return slow
20