# Last updated: 12/5/2026, 1:17:24 AM
class NumArray:

    # Approach 1: Prefix sums
    # Time: __init__ O(n); sumRange O(1)
    # Space: O(n)
    def __init__(self, nums: list[int]):
        self.nums = []
        total = 0

        for num in nums:
            total += num
            self.nums.append(total)

    def sumRange(self, left: int, right: int) -> int:
        if left == 0:
            return self.nums[right]

        return self.nums[right] - self.nums[left - 1]


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)
