# Last updated: 12/5/2026, 1:17:24 AM
class NumArray:

    # Approach 1: Prefix sums
    # Time: __init__ O(n); sumRange O(1)
    # Space: O(n)
    def __init__(self, nums: list[int]):
        self.prefix = [0]
        for num in nums:
            self.prefix.append(self.prefix[-1] + num)

    def sumRange(self, left: int, right: int) -> int:
        return self.prefix[right + 1] - self.prefix[left]

    # Approach 2: Segment tree
    # Time: __init__ O(n); sumRange O(log n)
    # Space: O(n)
    # A segment tree also supports point updates in O(log n).

    # Approach 3: Fenwick tree
    # Time: __init__ O(n) with linear construction; sumRange O(log n)
    # Space: O(n); point updates take O(log n).

    # Approach 4: AVL tree augmented with subtree sums
    # Time: __init__ O(n) when built balanced from indices; sumRange O(log n)
    # Space: O(n); point updates take O(log n).


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)
