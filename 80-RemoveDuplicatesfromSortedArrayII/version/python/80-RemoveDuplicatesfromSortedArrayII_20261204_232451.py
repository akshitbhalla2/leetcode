# Last updated: 12/4/2026, 11:24:51 PM
1class Solution:
2    def removeDuplicates(self, nums: list[int]) -> int:
3
4        if len(nums) <= 1:
5            return len(nums)
6
7        left = 1
8        
9        for right in range(2, len(nums)): 
10            if nums[left - 1] != nums[right]:
11                left += 1
12                nums[left] = nums[right]
13
14        return left + 1           