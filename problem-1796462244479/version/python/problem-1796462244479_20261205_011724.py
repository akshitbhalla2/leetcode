# Last updated: 12/5/2026, 1:17:24 AM
1class NumArray:
2
3    def __init__(self, nums: list[int]):
4        self.nums = []
5        total = 0
6
7        for num in nums:
8            total += num
9            self.nums.append(total)
10
11        
12    def sumRange(self, left: int, right: int) -> int:
13        if left == 0:
14            return self.nums[right]
15
16        return self.nums[right] - self.nums[left - 1]
17
18
19# Your NumArray object will be instantiated and called as such:
20# obj = NumArray(nums)
21# param_1 = obj.sumRange(left,right)