# Last updated: 12/4/2026, 2:17:25 PM
1class Solution:
2    def removeDuplicates(self, nums: list[int]) -> int:
3
4        left = 0
5        
6        for right in range(1, len(nums)): 
7            if nums[left] != nums[right]:
8                left += 1
9                nums[left] = nums[right]
10            else:
11                if left == 0:
12                    left += 1
13                    nums[left] = nums[right]
14                else:
15                    if nums[left - 1] == nums[left]:
16                        continue
17                    else:
18                        left += 1
19                        nums[left] = nums[right]
20
21        return left + 1           