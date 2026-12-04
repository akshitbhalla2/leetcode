# Last updated: 12/4/2026, 2:29:33 PM
1class Solution:
2    def removeDuplicates(self, nums: list[int]) -> int:
3
4        left = 1
5        
6        for right in range(2, len(nums)): 
7            if nums[left - 1] != nums[right]:
8                left += 1
9                nums[left] = nums[right]
10
11        return left + 1           