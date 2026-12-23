# Last updated: 11/15/2026, 5:29:48 PM
class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:

        # # Approach 1: List concatenation
        # # Time: O(n)
        # # Space: O(n)
        # # return nums + nums

        # # Approach 2: Preallocate and fill
        # # Time: O(n)
        # # Space: O(n)
        # size = len(nums)
        # ans = [0] * size * 2
        # for i in range(size):
        #     ans[i] = nums[i]
        #     ans[i + size] = nums[i]
        # return ans

        # Approach 3: Append the original elements
        # Time: O(n)
        # Space: O(n) for the returned array
        size = len(nums)
        for i in range(size):
            nums.append(nums[i])
        return nums
