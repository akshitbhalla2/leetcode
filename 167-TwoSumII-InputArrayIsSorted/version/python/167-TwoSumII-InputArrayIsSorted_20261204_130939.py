# Last updated: 12/4/2026, 1:09:39 PM
1class Solution:
2    def twoSum(self, numbers: list[int], target: int) -> list[int]:
3
4        left, right = 0, len(numbers) - 1
5
6        while left < right:
7            total = numbers[left] + numbers[right]
8
9            if total == target:
10                return [left + 1, right + 1]
11            elif total > target:
12                right -= 1
13            else:
14                left += 1
15        
16        return [left + 1, right + 1]