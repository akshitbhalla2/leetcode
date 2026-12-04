# Last updated: 12/4/2026, 2:44:02 AM
1class Solution:
2    def removeDuplicates(self, nums: list[int]) -> int:
3
4        left = 0
5        for right in range(len(nums)):
6            if nums[left] != nums[right]:
7                left += 1
8                nums[left] = nums[right]
9
10        return left + 1
11        